"""Fleet platform API: board health and OTA updates.

Listens to the boards over MQTT, keeps the last state of each board, works out its
health (ok / warning / critical / offline), raises alerts, serves the dashboard and
the firmware files, and sends OTA orders.

MQTT topics (one board = cartes/<id>/...):
    status        retained, "online" / "offline" (the broker's last will sets offline)
    heartbeat     JSON every HEARTBEAT seconds: firmware, uptime, radar counters, ...
    ota           platform -> board: {"version", "url", "md5", "size"}
    ota/progress  board -> platform: {"state", "version", "detail"}

HTTP:
    GET  /                       dashboard
    GET  /api/cartes             every board with its state and health
    GET  /api/events             latest events (alerts, OTA)
    GET  /api/firmwares          available firmware versions
    PUT  /api/firmwares/<ver>    upload a firmware (body = the .bin)
    POST /api/deploy             {"version", "cartes": [ids]} -> OTA order
    GET  /firmwares/<file>       firmware download (used by the boards)
"""

import csv
import hashlib
import json
import os
import re
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import paho.mqtt.client as mqtt

MQTT_HOST = os.environ.get("MQTT_HOST", "mosquitto")
MQTT_PASSWORD = os.environ["API_MQTT_PASSWORD"]
CARTES_CSV = Path(os.environ.get("CARTES_CSV", "/config/cartes.csv"))
FIRMWARE_DIR = Path(os.environ.get("FIRMWARE_DIR", "/firmwares"))
# Base URL the BOARDS use to download firmware (must be reachable from the sites)
FIRMWARE_BASE_URL = os.environ.get("FIRMWARE_BASE_URL", "http://api:8000").rstrip("/")
STATE_FILE = Path(os.environ.get("STATE_FILE", "/data/state.json"))
OFFLINE_AFTER_S = int(os.environ.get("OFFLINE_AFTER_S", "90"))
ALERT_WEBHOOK = os.environ.get("ALERT_WEBHOOK", "")
OTA_REBOOT_GRACE_S = int(os.environ.get("OTA_REBOOT_GRACE_S", "120"))
PORT = int(os.environ.get("PORT", "8000"))

# Health thresholds
LAMP_MAX_HOURS = 9000          # Config.h: LAMP_MAX_HOURS
LAMP_WARN_RATIO = 0.9
VOLTAGE_LOW = 4.75             # Config.h: POWER_RESTORE_THRESHOLD_V
RSSI_WEAK = -80
BAD_FRAME_RATIO = 0.10

FIRMWARE_NAME = re.compile(r"^radar-(?P<version>[0-9A-Za-z.\-]+)\.bin$")

lock = threading.Lock()
cartes = {}      # id -> state
events = []      # newest last
client = None


# ---------------------------------------------------------------------------
# State
# ---------------------------------------------------------------------------
def load_registry():
    """Boards come from config/cartes.csv; the password column is not kept here."""
    with CARTES_CSV.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cartes.setdefault(row["id"], {
                "id": row["id"], "client": row["client"], "site": row["site"],
                "online": False, "last_seen": None, "heartbeat": {},
                "ota": None, "health": "offline", "problems": ["jamais connectée"],
            })
    if STATE_FILE.exists():
        saved = json.loads(STATE_FILE.read_text())
        for cid, state in saved.get("cartes", {}).items():
            if cid in cartes:
                cartes[cid].update({k: state[k] for k in ("last_seen", "heartbeat", "ota") if k in state})
        events.extend(saved.get("events", []))


def save_state():
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps({"cartes": cartes, "events": events[-500:]}, ensure_ascii=False))
    tmp.replace(STATE_FILE)


def add_event(level, carte_id, message):
    event = {"t": time.time(), "level": level, "carte": carte_id, "message": message}
    events.append(event)
    del events[:-500]
    if ALERT_WEBHOOK and level in ("critical", "offline"):
        threading.Thread(target=send_webhook, args=(event,), daemon=True).start()


def send_webhook(event):
    carte = cartes.get(event["carte"], {})
    body = json.dumps({**event, "client": carte.get("client"), "site": carte.get("site")}).encode()
    try:
        req = urllib.request.Request(ALERT_WEBHOOK, body, {"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=5)
    except OSError as exc:
        print(f"[alert] webhook failed: {exc}", flush=True)


def evaluate(carte, now):
    """Health from the last heartbeat: list of problems, worst level wins."""
    hb = carte["heartbeat"]
    if not carte["last_seen"]:
        return "offline", ["jamais connectée"]
    silent = now - carte["last_seen"]
    if not carte["online"] or silent > OFFLINE_AFTER_S:
        if updating(carte, now):
            return "offline", [f"redémarrage pour la mise à jour {carte['ota']['version']}"]
        if not carte["online"]:
            return "offline", [f"déconnectée (dernier signal il y a {format_duration(silent)})"]
        return "offline", [f"aucun signal depuis {format_duration(silent)}"]

    critical, warning = [], []
    if hb.get("mode") == "error":
        critical.append("équipement en mode erreur")
    ok, bad = hb.get("frames_ok", 0), hb.get("frames_bad", 0)
    if ok == 0:
        critical.append("radar muet (aucune trame)")
    elif bad / max(ok + bad, 1) > BAD_FRAME_RATIO:
        warning.append(f"trames radar rejetées : {bad} / {ok + bad}")
    voltage = hb.get("voltage")
    if voltage is not None and voltage < VOLTAGE_LOW:
        warning.append(f"alimentation faible : {voltage:.2f} V")
    hours = hb.get("lamp_hours")
    if hours is not None and hours >= LAMP_MAX_HOURS * LAMP_WARN_RATIO:
        warning.append(f"lampe UV : {hours} h sur {LAMP_MAX_HOURS} h")
    rssi = hb.get("rssi")
    if rssi is not None and rssi < RSSI_WEAK:
        warning.append(f"Wi-Fi faible : {rssi} dBm")
    if hb.get("reset_reason") not in (None, "poweron", "software", "ota"):
        warning.append(f"dernier redémarrage : {hb['reset_reason']}")

    if critical:
        return "critical", critical + warning
    if warning:
        return "warning", warning
    return "ok", []


def updating(carte, now):
    """A board rebooting into a new firmware is offline on purpose, for a short while."""
    ota = carte["ota"]
    return bool(ota) and ota.get("state") in ("downloading", "rebooting") and now - ota.get("t", 0) < OTA_REBOOT_GRACE_S


def refresh(carte_id, now=None):
    """Recompute one board's health; log an event when its level changes."""
    now = now or time.time()
    carte = cartes[carte_id]
    level, problems = evaluate(carte, now)
    back_from_update = carte["health"] == "offline" and carte["problems"][:1] \
        and carte["problems"][0].startswith("redémarrage pour la mise à jour")
    if level != carte["health"] and not (level == "offline" and updating(carte, now)) \
            and not (level == "ok" and back_from_update):
        if level == "ok":
            add_event("ok", carte_id, "retour à la normale")
        else:
            add_event(level, carte_id, "; ".join(problems))
    carte["health"], carte["problems"] = level, problems


def format_duration(seconds):
    seconds = int(seconds)
    if seconds < 120:
        return f"{seconds} s"
    if seconds < 7200:
        return f"{seconds // 60} min"
    return f"{seconds // 3600} h"


def watchdog():
    """Boards that stop talking without a clean disconnect still turn offline."""
    while True:
        time.sleep(5)
        with lock:
            now = time.time()
            for carte_id in cartes:
                refresh(carte_id, now)
            save_state()


# ---------------------------------------------------------------------------
# MQTT
# ---------------------------------------------------------------------------
def on_connect(cl, userdata, flags, reason_code, properties):
    print(f"[mqtt] connected: {reason_code}", flush=True)
    cl.subscribe([("cartes/+/status", 1), ("cartes/+/heartbeat", 0), ("cartes/+/ota/progress", 1)])


def on_message(cl, userdata, msg):
    parts = msg.topic.split("/")
    carte_id, kind = parts[1], "/".join(parts[2:])
    with lock:
        carte = cartes.get(carte_id)
        if carte is None:
            print(f"[mqtt] unknown board {carte_id}, ignored", flush=True)
            return
        now = time.time()
        if kind == "status":
            carte["online"] = msg.payload == b"online"
            if carte["online"]:
                carte["last_seen"] = now
        elif kind == "heartbeat":
            try:
                carte["heartbeat"] = json.loads(msg.payload)
            except ValueError:
                return
            carte["online"], carte["last_seen"] = True, now
            finish_ota_if_done(carte)
        elif kind == "ota/progress":
            try:
                progress = json.loads(msg.payload)
            except ValueError:
                return
            carte["ota"] = {**(carte["ota"] or {}), **progress, "t": now}
            state = progress.get("state")
            if state == "failed":
                add_event("critical", carte_id, f"échec OTA {progress.get('version')} : {progress.get('detail', '')}")
            elif state == "rolled_back":
                add_event("critical", carte_id, f"OTA {progress.get('version')} annulée, retour à la version précédente")
        refresh(carte_id, now)
        save_state()


def finish_ota_if_done(carte):
    """The board reports its new version in its first heartbeat after the reboot."""
    ota = carte["ota"]
    if ota and ota.get("state") in ("sent", "downloading", "rebooting") \
            and carte["heartbeat"].get("fw") == ota.get("version"):
        ota["state"] = "done"
        add_event("ok", carte["id"], f"mise à jour {ota['version']} installée")


# ---------------------------------------------------------------------------
# Firmware and OTA
# ---------------------------------------------------------------------------
def firmwares():
    out = []
    for path in sorted(FIRMWARE_DIR.glob("radar-*.bin")):
        m = FIRMWARE_NAME.match(path.name)
        if not m:
            continue
        data = path.read_bytes()
        out.append({"version": m["version"], "file": path.name, "size": len(data),
                    "md5": hashlib.md5(data).hexdigest(), "added": path.stat().st_mtime})
    return out


def deploy(version, carte_ids):
    fw = next((f for f in firmwares() if f["version"] == version), None)
    if fw is None:
        raise ValueError(f"version inconnue : {version}")
    order = {"version": version, "url": f"{FIRMWARE_BASE_URL}/firmwares/{fw['file']}",
             "md5": fw["md5"], "size": fw["size"]}
    sent = []
    with lock:
        for carte_id in carte_ids:
            if carte_id not in cartes:
                continue
            client.publish(f"cartes/{carte_id}/ota", json.dumps(order), qos=1)
            cartes[carte_id]["ota"] = {"version": version, "state": "sent", "t": time.time()}
            sent.append(carte_id)
        if sent:
            add_event("info", ",".join(sent), f"mise à jour {version} envoyée à {len(sent)} carte(s)")
        save_state()
    return sent


# ---------------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------------
INDEX = Path(__file__).with_name("index.html")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send(200, "text/html; charset=utf-8", INDEX.read_bytes())
        elif self.path == "/api/cartes":
            with lock:
                body = json.dumps({"now": time.time(), "cartes": list(cartes.values())}, ensure_ascii=False)
            self.send(200, "application/json", body.encode())
        elif self.path == "/api/events":
            with lock:
                body = json.dumps(events[-100:][::-1], ensure_ascii=False)
            self.send(200, "application/json", body.encode())
        elif self.path == "/api/firmwares":
            self.send(200, "application/json", json.dumps(firmwares()).encode())
        elif self.path.startswith("/firmwares/"):
            name = self.path.rsplit("/", 1)[-1]
            path = FIRMWARE_DIR / name
            if FIRMWARE_NAME.match(name) and path.is_file():
                self.send(200, "application/octet-stream", path.read_bytes())
            else:
                self.send(404, "text/plain", b"not found")
        else:
            self.send(404, "text/plain", b"not found")

    def do_PUT(self):
        m = re.fullmatch(r"/api/firmwares/([0-9A-Za-z.\-]+)", self.path)
        if not m:
            return self.send(404, "text/plain", b"not found")
        data = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        # An ESP32 app image starts with the magic byte 0xE9
        if not data or data[0] != 0xE9:
            return self.error(400, "ce fichier n'est pas une image de firmware ESP32")
        (FIRMWARE_DIR / f"radar-{m[1]}.bin").write_bytes(data)
        with lock:
            add_event("info", "-", f"firmware {m[1]} ajouté ({len(data) // 1024} Ko)")
        self.send(201, "application/json", json.dumps({"version": m[1]}).encode())

    def do_POST(self):
        if self.path != "/api/deploy":
            return self.send(404, "text/plain", b"not found")
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            sent = deploy(str(body["version"]), list(body["cartes"]))
        except (KeyError, ValueError, TypeError) as exc:
            return self.error(400, str(exc))
        self.send(200, "application/json", json.dumps({"sent": sent}).encode())

    def error(self, code, message):
        self.send(code, "application/json", json.dumps({"error": message}, ensure_ascii=False).encode())

    def send(self, code, ctype, body):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def main():
    global client
    load_registry()
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="plateforme-api")
    client.username_pw_set("api", MQTT_PASSWORD)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect_async(MQTT_HOST, 1883)
    client.loop_start()
    threading.Thread(target=watchdog, daemon=True).start()
    print(f"Plateforme : http://localhost:{PORT}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
