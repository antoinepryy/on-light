"""Simulated boards: each one talks MQTT exactly like the real firmware.

One thread per board from config/cartes.csv, with its own login. Every HEARTBEAT_S
seconds it publishes its state; it applies OTA orders (download, MD5 check, reboot).

SCENARIOS gives some boards a problem, e.g. "C-0003:radar_off,C-0006:power_cut":
    radar_off    radar unplugged: no frames
    low_voltage  supply around 4.5 V
    lamp_worn    UV lamp near its end of life
    weak_wifi    poor Wi-Fi signal
    noisy_radar  many malformed frames
    power_cut    stops answering after 40 s, without a clean disconnect
A firmware version containing "bad" fails to boot: the board rolls back.
"""

import csv
import hashlib
import json
import os
import random
import threading
import time
import urllib.request

import paho.mqtt.client as mqtt

MQTT_HOST = os.environ.get("MQTT_HOST", "mosquitto")
HEARTBEAT_S = int(os.environ.get("HEARTBEAT_S", "10"))
START_VERSION = os.environ.get("START_VERSION", "1.0.0")
SCENARIOS = dict(item.split(":") for item in os.environ.get("SCENARIOS", "").split(",") if ":" in item)


class Board:
    def __init__(self, carte_id, password, scenario):
        self.id, self.scenario = carte_id, scenario
        self.fw, self.reset_reason = START_VERSION, "poweron"
        self.boot = time.time()
        self.lamp_hours = 8420 if scenario == "lamp_worn" else random.randint(300, 4000)
        self.lamp_cycles = random.randint(100, 2000)
        self.alive = True
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=carte_id)
        self.client.username_pw_set(carte_id, password)
        # Last will: the broker publishes "offline" if the board vanishes
        self.client.will_set(self.topic("status"), "offline", qos=1, retain=True)
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message

    def topic(self, name):
        return f"cartes/{self.id}/{name}"

    def on_connect(self, client, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            print(f"[{self.id}] refused by the broker: {reason_code}", flush=True)
            return
        client.publish(self.topic("status"), "online", qos=1, retain=True)
        client.subscribe(self.topic("ota"), qos=1)

    def on_message(self, client, userdata, msg):
        order = json.loads(msg.payload)
        threading.Thread(target=self.apply_ota, args=(order,), daemon=True).start()

    def progress(self, state, version, detail=""):
        self.client.publish(self.topic("ota/progress"),
                            json.dumps({"state": state, "version": version, "detail": detail}), qos=1)

    def apply_ota(self, order):
        version = order["version"]
        if version == self.fw:
            self.progress("done", version, "déjà installée")
            return
        self.progress("downloading", version)
        try:
            data = urllib.request.urlopen(order["url"], timeout=30).read()
        except OSError as exc:
            self.progress("failed", version, f"téléchargement impossible : {exc}")
            return
        if hashlib.md5(data).hexdigest() != order["md5"]:
            self.progress("failed", version, "empreinte MD5 incorrecte, fichier rejeté")
            return
        time.sleep(2)                                  # writing to the second partition
        self.progress("rebooting", version)
        self.reboot()
        if "bad" in version:
            # The new image does not confirm itself: the bootloader returns to the old one
            self.reset_reason = "panic"
            self.progress("rolled_back", version, "la nouvelle version n'a pas démarré")
        else:
            self.fw, self.reset_reason = version, "ota"

    def reboot(self):
        self.client.publish(self.topic("status"), "offline", qos=1, retain=True)
        self.client.disconnect()
        self.client.loop_stop()           # disconnect() ends the network loop
        time.sleep(4)
        self.boot = time.time()
        self.client.reconnect()
        self.client.loop_start()
        time.sleep(1)

    def heartbeat(self):
        ok = 0 if self.scenario == "radar_off" else random.randint(560, 610)
        bad = random.randint(80, 140) if self.scenario == "noisy_radar" else random.randint(0, 3)
        self.lamp_hours += 0 if random.random() < 0.9 else 1
        state = {
            "fw": self.fw,
            "uptime_s": int(time.time() - self.boot),
            "reset_reason": self.reset_reason,
            "rssi": random.randint(-88, -82) if self.scenario == "weak_wifi" else random.randint(-67, -52),
            "frames_ok": ok,
            "frames_bad": bad,
            "voltage": round(random.uniform(4.42, 4.58) if self.scenario == "low_voltage" else random.uniform(4.95, 5.1), 2),
            "lamp_hours": self.lamp_hours,
            "lamp_cycles": self.lamp_cycles,
            "mode": "normal",
            "free_heap": random.randint(180000, 200000),
        }
        self.client.publish(self.topic("heartbeat"), json.dumps(state))

    def run(self):
        time.sleep(random.uniform(0, 3))               # boards do not all boot at once
        self.client.connect(MQTT_HOST, 1883, keepalive=15)
        self.client.loop_start()
        started = time.time()
        while self.alive:
            if self.client.is_connected():
                self.heartbeat()
            if self.scenario == "power_cut" and time.time() - started > 40:
                # Power lost: no goodbye, the broker notices the silence and sends the last will
                self.client.loop_stop()
                self.client.socket().close()
                print(f"[{self.id}] power cut", flush=True)
                return
            time.sleep(HEARTBEAT_S)


def main():
    with open("/config/cartes.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        board = Board(row["id"], row["password"], SCENARIOS.get(row["id"], "ok"))
        threading.Thread(target=board.run, daemon=True).start()
        print(f"[{row['id']}] simulated board started ({board.scenario})", flush=True)
    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()
