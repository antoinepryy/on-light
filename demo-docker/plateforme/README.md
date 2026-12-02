# Plateforme de supervision et de mise à jour des cartes

Voir à distance si chaque carte installée chez un client va bien, être alerté quand ce n'est pas le cas, et lui envoyer une nouvelle version du firmware (OTA) sans câble.

## Démarrer

```bash
cp .env.example .env        # puis remplacer API_MQTT_PASSWORD
docker compose up -d --build
```

Tableau de bord : http://localhost:8000. Six cartes simulées démarrent avec la plateforme, dont quatre ont un problème volontaire (radar muet, alimentation faible, lampe UV usée, coupure de courant au bout de 40 s).

Arrêt : `docker compose down` (ajouter `-v` pour effacer l'historique).

## Fonctionnement

```
carte ──MQTT──> mosquitto <──MQTT── api ──HTTP──> tableau de bord
carte <─HTTP── api (/firmwares/…)   téléchargement OTA
```

| Canal MQTT | Sens | Contenu |
|---|---|---|
| `cartes/<id>/status` | carte → plateforme | `online` / `offline` (dernière volonté : le serveur MQTT publie `offline` si la carte disparaît) |
| `cartes/<id>/heartbeat` | carte → plateforme | toutes les 60 s : version, durée de fonctionnement, cause du dernier redémarrage, Wi-Fi, trames radar reçues et rejetées, mémoire libre |
| `cartes/<id>/ota` | plateforme → carte | ordre de mise à jour : version, adresse du fichier, empreinte MD5 |
| `cartes/<id>/ota/progress` | carte → plateforme | `downloading`, `rebooting`, `failed`, `rolled_back` |

Les positions détectées par le radar restent sur la carte : seuls des compteurs en sortent.

**État d'une carte** (`api/server.py`, fonction `evaluate`) :

| État | Quand |
|---|---|
| hors ligne | déconnectée, ou silencieuse depuis plus de `OFFLINE_AFTER_S` (35 s en démo) |
| en panne | radar muet, ou équipement en mode erreur |
| à surveiller | plus de 10 % de trames rejetées, alimentation sous 4,75 V, lampe UV au-delà de 90 % de sa durée de vie, Wi-Fi sous −80 dBm, redémarrage anormal (plantage, chien de garde, chute de tension) |
| bon état | aucun des cas précédents |

Chaque changement d'état est inscrit dans les événements. Si `ALERT_WEBHOOK` est renseigné dans `.env`, les passages en panne et hors ligne y sont envoyés en JSON (n8n, Slack…).

**Mise à jour OTA** : choisir une version, cocher les cartes, « Déployer ». La carte télécharge le fichier, vérifie son empreinte MD5, l'écrit dans sa deuxième partition puis redémarre dessus. Si la nouvelle version ne joint pas la plateforme dans les 2 minutes, elle s'invalide et la carte revient à l'ancienne. La plateforme affiche « annulée (retour arrière) ». Un redémarrage dû à une mise à jour ne déclenche pas d'alerte « hors ligne ».

Publier une version : le formulaire du tableau de bord, ou

```bash
curl -T Radar.ino.bin http://localhost:8000/api/firmwares/1.3.0
```

C'est le `.bin` du programme seul qu'il faut publier, pas `merged.bin`. La plateforme refuse un fichier qui n'est pas une image ESP32.

## Ajouter une carte

1. Ajouter une ligne à `config/cartes.csv` : identifiant, client, site, mot de passe (un mot de passe différent par carte, par exemple `openssl rand -hex 16`).
2. `docker compose restart mosquitto api`.
3. Flasher la carte avec `firmware/RadarConnecte` (ci-dessous), en reportant son identifiant et son mot de passe dans `secrets.h`.

Chaque carte n'a accès qu'à ses propres canaux : une carte ne peut pas se faire passer pour une autre, et un mauvais mot de passe est refusé.

## Firmware de la carte

`firmware/RadarConnecte/RadarConnecte.ino` : lecture du radar (même format de trame que Radar2460Calibration), Wi-Fi, MQTT, état de santé, OTA avec retour arrière. Bibliothèques : PubSubClient, ArduinoJson.

```bash
cp firmware/RadarConnecte/secrets.example.h firmware/RadarConnecte/secrets.h   # Wi-Fi, IP du Mac, identité
```

Pour qu'une vraie carte télécharge ses mises à jour, `FIRMWARE_BASE_URL` doit pointer vers une adresse qu'elle peut joindre (`http://<IP du Mac>:8000` en local).

Compilé pour la XIAO ESP32-C3 : 1,04 Mo, 81 % de l'emplacement programme. Pas encore essayé sur une vraie carte.

## Passer en production

Cette démo tourne sans chiffrement. Avant d'y connecter des cartes chez des clients :

- **TLS** : MQTT sur le port 8883 et HTTPS pour les firmwares (Coolify fournit les certificats), et `WiFiClientSecure` côté carte.
- **Firmwares signés** (Secure Boot) pour qu'un fichier modifié ne puisse pas être installé.
- **Accès au tableau de bord** protégé (il n'a aucune authentification ici).
- **Mots de passe** des cartes générés au hasard, hors du dépôt Git.
- **Sauvegarde** du volume `api-data` (historique et état).
- **Configuration du Wi-Fi** à l'installation sans recompiler (portail de configuration du type WiFiManager).
