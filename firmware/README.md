# Firmware Radiateur Acova TAQ-100-078-1 (Waveshare ESP32-C6-LCD-1.47)

Firmware natif **ESP-IDF v5.4.1**, écrit le 13/12/2026 pour :
- la carte de développement Waveshare ESP32-C6-LCD-1.47 ;
- le brochage de la carte KiCad **indice K** (triac `Q1` et relais de sécurité `RL1`).

> ⚠️ **Pas pour la carte indice N** (spec du 15/12 : plus de triac, relais de puissance, autre brochage). Voir [DESCRIPTION-FIRMWARE.md](DESCRIPTION-FIRMWARE.md), § 2.

**Description complète** (architecture, écran, console USB, Wi-Fi, page web, API, essais) : [DESCRIPTION-FIRMWARE.md](DESCRIPTION-FIRMWARE.md).

## Fonctionnalités

- **Écran TFT 1,47" ST7789 (Portrait 172 × 320)** :
  - Bandeau haut : état Wi-Fi (`Wi-Fi OK`, `Connexion`, `Hors ligne`, `Pas Wi-Fi`).
  - Carte centrale : température actuelle en grand format + type de sonde (`DS18B20`, `CTN 10k` ou `SONDE ABSENTE`).
  - Carte consigne : température souhaitée + pastille d'état (`CHAUFFE`, `VEILLE`, `DEFAUT`).
  - Bandeau bas : **adresse IP complète** (dès que le Wi-Fi est connecté) ou rappel de la commande USB.
- **Console UART USB (`USB_SERIAL_JTAG`, port USB-C)** :
  - `wifi <SSID> <MOT_DE_PASSE>` — enregistre le Wi-Fi en NVS et se connecte (guillemets acceptés pour les espaces).
  - `ssid <SSID>` / `pass <MDP>` / `connect` — saisie séparée.
  - `temp <valeur>` — règle la consigne (7,0 à 28,0 °C, pas de 0,5 °C).
  - `status` — affiche température, sonde, consigne, relais/triac, Wi-Fi et IP.
  - `forget` — efface les identifiants Wi-Fi.
  - `help` — affiche l'aide.
- **Site web embarqué (`http://<IP>/`)** :
  - Affiche la température actuelle, la température souhaitée, l'état de chauffe et la sonde.
  - Boutons **`−`** et **`+`** (pas de 0,5 °C) pour ajuster la consigne en temps réel.
- **Sécurité matérielle** :
  - Auto-détection sonde d'ambiance sur `GPIO0` : **DS18B20 (1-Wire)** en priorité, repli **CTN 10 kΩ B3435**.
  - Surveillance CTN corps optionnelle sur `GPIO1` (coupure à 85 °C).
  - Relais de sécurité `RL1` (`GPIO23`) + triac zéro-crossing `Q1` (`GPIO20`) avec temporisation ≥ 25 ms et watchdog matériel.
  - `UART0` désactivé pour libérer `GPIO16`/`GPIO17` (`LED_V` / `LED_R`).

## Compilation et flash

> **Sécurité** : toujours débrancher la carte du secteur 230 V avant de brancher l'USB-C.

```bat
:: Compiler (incrémental ; « build.bat » seul repart de zéro)
build.bat build

:: Flasher et ouvrir la console USB (remplacer COM5 par le port de l'ESP32-C6)
build.bat -p COM5 flash monitor
```

- La compilation se fait sur G:, dans `G:\Outils-ESPHome\build-firmware-natif`, hors OneDrive.
- `build.bat` relance seul jusqu'à 3 fois si un fichier de ninja est verrouillé.
