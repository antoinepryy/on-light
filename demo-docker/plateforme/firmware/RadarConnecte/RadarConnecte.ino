// Radar LD2460 + fleet platform: health reports and OTA updates over Wi-Fi.
//
//  - every HEARTBEAT_MS: firmware version, uptime, reset reason, Wi-Fi signal,
//    radar frames received / rejected, free memory -> cartes/<id>/heartbeat
//  - last will "offline" on cartes/<id>/status: the platform sees a power cut
//  - OTA order on cartes/<id>/ota: download, MD5 check, write to the spare
//    partition, reboot. The new image must reach the platform within
//    OTA_CONFIRM_MS, otherwise it marks itself invalid and the bootloader
//    returns to the previous version (rollback).
//  - radar positions stay on the board: only counters leave it.
//
// Libraries: PubSubClient, ArduinoJson. Board: XIAO_ESP32C3.

#include <WiFi.h>
#include <HTTPClient.h>
#include <Update.h>
#include <Preferences.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>
#include "esp_ota_ops.h"
#include "secrets.h"

#define FW_VERSION       "1.0.0"
#define HEARTBEAT_MS     60000UL
#define OTA_CONFIRM_MS   120000UL   // new firmware: time allowed to reach the platform
#define PIN_RADAR_RX     20
#define PIN_RADAR_TX     21

// ===============================
// Radar (same frame format as Radar2460Calibration)
// F4 F3 F2 F1 | type | len (u16 LE, whole frame) | data | F8 F7 F6 F5
// ===============================
static const uint8_t FRAME_HEADER[4] = {0xF4, 0xF3, 0xF2, 0xF1};
static const uint8_t FRAME_FOOTER[4] = {0xF8, 0xF7, 0xF6, 0xF5};
static const uint16_t FRAME_HEADER_LEN = 7;
static const uint16_t FRAME_MIN_LEN = FRAME_HEADER_LEN + sizeof(FRAME_FOOTER);

HardwareSerial radarSerial(1);
uint8_t frame[128];
uint16_t frameIndex = 0;
uint32_t framesOk = 0, framesBad = 0;   // since the last heartbeat

// ===============================
// Platform
// ===============================
WiFiClient net;
PubSubClient mqtt(net);
Preferences prefs;
char topicStatus[48], topicHeartbeat[48], topicOta[48], topicProgress[56];
unsigned long lastHeartbeat = 0, lastMqttTry = 0, bootMillis = 0;
bool pendingVerify = false;       // running a new image not yet confirmed
bool bootedByOta = false;         // this boot follows an OTA update

// OTA order received in the MQTT callback, applied from loop()
bool otaRequested = false;
String otaVersion, otaUrl, otaMd5;

// The Arduino core asks this at boot: true = "I will confirm the new image myself"
extern "C" bool verifyRollbackLater() { return true; }

const char* resetReason() {
    switch (esp_reset_reason()) {
        case ESP_RST_POWERON:  return "poweron";
        case ESP_RST_SW:       return "software";
        case ESP_RST_PANIC:    return "panic";
        case ESP_RST_INT_WDT:
        case ESP_RST_TASK_WDT:
        case ESP_RST_WDT:      return "watchdog";
        case ESP_RST_BROWNOUT: return "brownout";
        default:               return "other";
    }
}

void publishProgress(const char* state, const String& version, const char* detail = "") {
    JsonDocument doc;
    doc["state"] = state;
    doc["version"] = version;
    doc["detail"] = detail;
    char buf[192];
    size_t n = serializeJson(doc, buf);
    mqtt.publish(topicProgress, (const uint8_t*)buf, n, false);
}

// ===============================
// Radar reading: counts valid and rejected frames
// ===============================
void readRadar() {
    while (radarSerial.available()) {
        uint8_t b = radarSerial.read();
        if (frameIndex < sizeof(FRAME_HEADER)) {
            if (b == FRAME_HEADER[frameIndex])  frame[frameIndex++] = b;
            else if (b == FRAME_HEADER[0])      { frame[0] = b; frameIndex = 1; }
            else                                frameIndex = 0;
            continue;
        }
        frame[frameIndex++] = b;
        if (frameIndex < FRAME_HEADER_LEN) continue;

        uint16_t len = frame[5] | (frame[6] << 8);
        if (len < FRAME_MIN_LEN || len > sizeof(frame)) { framesBad++; frameIndex = 0; continue; }
        if (frameIndex < len) continue;

        if (memcmp(&frame[len - sizeof(FRAME_FOOTER)], FRAME_FOOTER, sizeof(FRAME_FOOTER)) == 0) framesOk++;
        else framesBad++;
        frameIndex = 0;
    }
}

// ===============================
// MQTT
// ===============================
void onMessage(char* topic, byte* payload, unsigned int length) {
    if (strcmp(topic, topicOta) != 0) return;
    JsonDocument doc;
    if (deserializeJson(doc, payload, length)) return;
    otaVersion = doc["version"].as<String>();
    otaUrl = doc["url"].as<String>();
    otaMd5 = doc["md5"].as<String>();
    otaRequested = true;
}

void connectMqtt() {
    if (mqtt.connected() || WiFi.status() != WL_CONNECTED) return;
    if (millis() - lastMqttTry < 5000) return;
    lastMqttTry = millis();
    // Last will: the broker publishes "offline" if the board disappears
    if (!mqtt.connect(DEVICE_ID, DEVICE_ID, DEVICE_PASSWORD, topicStatus, 1, true, "offline")) return;
    mqtt.publish(topicStatus, "online", true);
    mqtt.subscribe(topicOta, 1);

    // The new image reached the platform: keep it
    if (pendingVerify) {
        esp_ota_mark_app_valid_cancel_rollback();
        pendingVerify = false;
        Serial.println("[OTA] new firmware confirmed");
    }
    // An update was attempted before the last reboot
    String pending = prefs.getString("ota_pending", "");
    if (pending.length()) {
        if (pending != FW_VERSION) publishProgress("rolled_back", pending, "la nouvelle version n'a pas démarré");
        prefs.remove("ota_pending");
    }
    lastHeartbeat = 0;   // report at once
}

void sendHeartbeat() {
    JsonDocument doc;
    doc["fw"] = FW_VERSION;
    doc["uptime_s"] = (millis() - bootMillis) / 1000;
    doc["reset_reason"] = bootedByOta ? "ota" : resetReason();
    doc["rssi"] = WiFi.RSSI();
    doc["frames_ok"] = framesOk;
    doc["frames_bad"] = framesBad;
    doc["mode"] = "normal";
    doc["free_heap"] = ESP.getFreeHeap();
    char buf[256];
    size_t n = serializeJson(doc, buf);
    mqtt.publish(topicHeartbeat, (const uint8_t*)buf, n, false);
    framesOk = framesBad = 0;
}

// ===============================
// OTA: download into the spare partition, check MD5, reboot
// ===============================
void applyOta() {
    otaRequested = false;
    if (otaVersion == FW_VERSION) { publishProgress("done", otaVersion, "déjà installée"); return; }
    publishProgress("downloading", otaVersion);

    HTTPClient http;
    http.begin(otaUrl);
    int code = http.GET();
    if (code != HTTP_CODE_OK) {
        publishProgress("failed", otaVersion, "téléchargement impossible");
        http.end();
        return;
    }
    int size = http.getSize();
    if (size <= 0 || !Update.begin(size)) {
        publishProgress("failed", otaVersion, "pas assez de place pour la nouvelle version");
        http.end();
        return;
    }
    Update.setMD5(otaMd5.c_str());
    size_t written = Update.writeStream(*http.getStreamPtr());
    http.end();
    // end() checks the MD5 and only then makes the new partition the boot one
    if (written != (size_t)size || !Update.end()) {
        publishProgress("failed", otaVersion, Update.errorString());
        return;
    }
    prefs.putString("ota_pending", otaVersion);
    prefs.putBool("ota_boot", true);
    publishProgress("rebooting", otaVersion);
    mqtt.loop();
    delay(500);
    ESP.restart();
}

// ===============================
// SETUP / LOOP
// ===============================
void setup() {
    Serial.begin(115200);
    bootMillis = millis();
    prefs.begin("platform", false);
    bootedByOta = prefs.getBool("ota_boot", false);
    prefs.putBool("ota_boot", false);

    esp_ota_img_states_t state;
    if (esp_ota_get_state_partition(esp_ota_get_running_partition(), &state) == ESP_OK
            && state == ESP_OTA_IMG_PENDING_VERIFY) {
        pendingVerify = true;
        Serial.println("[OTA] new firmware: waiting for the platform to confirm it");
    }

    snprintf(topicStatus, sizeof(topicStatus), "cartes/%s/status", DEVICE_ID);
    snprintf(topicHeartbeat, sizeof(topicHeartbeat), "cartes/%s/heartbeat", DEVICE_ID);
    snprintf(topicOta, sizeof(topicOta), "cartes/%s/ota", DEVICE_ID);
    snprintf(topicProgress, sizeof(topicProgress), "cartes/%s/ota/progress", DEVICE_ID);

    radarSerial.begin(115200, SERIAL_8N1, PIN_RADAR_RX, PIN_RADAR_TX);
    WiFi.mode(WIFI_STA);
    WiFi.setAutoReconnect(true);
    WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
    mqtt.setServer(MQTT_HOST, MQTT_PORT);
    mqtt.setBufferSize(512);
    mqtt.setCallback(onMessage);

    Serial.printf("\n=== %s firmware %s (%s) ===\n", DEVICE_ID, FW_VERSION, resetReason());
}

void loop() {
    readRadar();
    connectMqtt();
    mqtt.loop();

    // New image that never reached the platform: give it up, back to the old one
    if (pendingVerify && millis() - bootMillis > OTA_CONFIRM_MS) {
        Serial.println("[OTA] new firmware not confirmed: rolling back");
        esp_ota_mark_app_invalid_rollback_and_reboot();
    }

    if (mqtt.connected() && (lastHeartbeat == 0 || millis() - lastHeartbeat >= HEARTBEAT_MS)) {
        lastHeartbeat = millis();
        sendHeartbeat();
    }
    if (otaRequested && mqtt.connected()) applyOta();
}
