// Copy this file to secrets.h (git-ignored) and fill it in for each board.
#pragma once

#define WIFI_SSID        "wifi-du-site"
#define WIFI_PASSWORD    "mot-de-passe-wifi"

// Platform broker (the Mac's IP on the local network for the demo)
#define MQTT_HOST        "192.168.1.14"
#define MQTT_PORT        1883

// Board identity: one line of config/cartes.csv (id + password)
#define DEVICE_ID        "C-0001"
#define DEVICE_PASSWORD  "demo-pass-0001"
