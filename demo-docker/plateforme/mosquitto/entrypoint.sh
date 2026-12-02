#!/bin/sh
# Build the broker's password file from config/cartes.csv (id,client,site,password)
# plus the API's own login, then start Mosquitto.
set -e

PASSWD=/mosquitto/data/passwd
mkdir -p /mosquitto/data
: > "$PASSWD"

echo "api:${API_MQTT_PASSWORD:?API_MQTT_PASSWORD is required}" >> "$PASSWD"
# Skip the CSV header; id = column 1, password = column 4
tail -n +2 /config/cartes.csv | while IFS=, read -r id client site password; do
    [ -n "$id" ] && echo "${id}:${password}" >> "$PASSWD"
done

chown mosquitto:mosquitto "$PASSWD"
chmod 0700 "$PASSWD"
mosquitto_passwd -U "$PASSWD"     # hash the plain-text passwords in place

# The broker refuses world-readable ACLs in future versions: use a private copy
install -m 0700 -o mosquitto -g mosquitto /mosquitto/config/acl /mosquitto/data/acl

exec mosquitto -c /mosquitto/config/mosquitto.conf
