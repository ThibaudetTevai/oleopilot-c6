# Spécification matérielle — Radiateur Acova TAQ-100-078-1 (`ESP32-C6-WROOM-1U-N8` + écran 1,47" ST7789)

Document de référence pour le développement du firmware (carte KiCad **indice N** du 15/12/2026, brochage identique à l'indice M, schéma `kicad/radiateur-acova.kicad_sch`).

## 1. Vue d'ensemble matérielle

| Paramètre | Valeur |
|---|---|
| **Radiateur** | Acova TAÏGA TAQ-100-078-1, bain d'huile 1 000 W (résistance mesurée **54,6 Ω**, ≈ 969 W / 4,21 A à 230 V). **Carte dimensionnée jusqu'à 2 000 W** (8,7 A à 230 V, 9,6 A à 253 V) |
| **Module MCU** | **`ESP32-C6-WROOM-1U-N8`** (8 Mo Flash, Wi-Fi 6 / BLE 5 / Thread / Zigbee, USB-C natif sur GPIO12/13 + `J2` UART0) |
| **Alimentation** | `+5 V` isolé (Mean Well IRM-03-5 via D1 SS14, ou USB-C `J1` via D3 SS14 anti-retour) → régulateur LDO `U2` (`AMS1117-3.3`) → `+3,3 V` |
| **Étage de puissance 230 V** | En série : Fusible CMS soudé `F1` T 12,5 A 250 V (Schurter UMT-H `3403.0285.11`, sans support) → **Relais de puissance `RL1`** (`HF115F/005-1HS3` ou Omron `G2RL-1A-E` 5 V, contact NO **16 A**) → `CN3` → Résistance chauffante → `CN4` relié directement au Neutre `CN5`. **Sans triac ni dissipateur.** |
| **Écran LCD** | Module TFT IPS 1,47" **172 × 320 ST7789 SPI** 8 broches (`J5` Portrait ou `J6` Paysage en parallèle) |
| **Programmation** | USB-C `J1` (natif GPIO12/13) + boutons `SW1` (`RST`) et `SW2` (`BOOT`) + connecteur 6 broches **`J2`** (`3V3, GND, TXD0, RXD0, EN, BOOT`) pour flashage sans USB |
| **Isolement** | Barrière 230 V / TBTS ≥ 8 mm (ligne de fuite ≥ 11,38 mm), optocoupleurs `U4`/`U5`, relais `RL1`, alim isolée `PS1` |

---

## 2. Brochage câblé sur `U1` (`ESP32-C6-WROOM-1U-N8`)

| Pin U1 | GPIO ESP32-C6 | Net schéma | Sens | Tensions | Rôle | Commentaires firmware |
|---|---|---|---|---|---|---|
| **8** | **GPIO0** (ADC1_CH0) | `/SONDE` | Entrée / Bidir. | **0–3,3 V** | **Sonde d'ambiance** (`J3`) | **CTN 10 kΩ** (B3950/B3435, 2 fils entre `SIG` et `GND`) **ou DS18B20** (3 fils). Pull-up `R8` 4,7 kΩ 1 %, série `R20` 100 Ω, TVS `D4`. Contrôler la valeur **brute** (−10 à +60 °C) avant tout offset. |
| **9** | **GPIO1** (ADC1_CH1) | `/CTN` | Entrée ADC | **0–3,3 V** | **CTN corps** (option, `J4`) | CTN 10 kΩ B3950, pull-up `R9` 2,2 kΩ 1 %, filtre `C6` 100 nF. Coupure surchauffe **85 °C** + **détection logicielle relais collé**. |
| **27** | **GPIO2** (ADC1_CH2) | `/MODE` | Entrée ADC | **0–3,0 V** | **Potentiomètre MODE** (`PT1`) | 22 kΩ linéaire d'origine, `R10` 2,2 kΩ vers +3,3 V, `C7` 100 nF. Atténuation ADC **12 dB**. |
| **26** | **GPIO3** (ADC1_CH3) | `/TEMP` | Entrée ADC | **0–3,0 V** | **Potentiomètre TEMP** (`PT2`) | 22 kΩ linéaire d'origine, `R11` 2,2 kΩ vers +3,3 V, `C8` 100 nF. Consigne locale autonome sans Wi-Fi. |
| **6** | **GPIO6** (FSPICLK) | `/LCD_SCL` | Sortie SPI | 0 / 3,3 V | **Horloge SPI écran** (`J5`/`J6` pin 3) | ST7789 172 × 320 (`offset_x = 34` en portrait). |
| **7** | **GPIO7** (FSPID) | `/LCD_SDA` | Sortie SPI | 0 / 3,3 V | **MOSI SPI écran** (`J5`/`J6` pin 4) | |
| **11** | **GPIO10** | `/LCD_CS` | Sortie | 0 / 3,3 V | **CS écran** (`J5`/`J6` pin 7) | |
| **23** | **GPIO15** | `/LCD_DC` | Sortie | 0 / 3,3 V | **DC écran** (`J5`/`J6` pin 6) | |
| **19** | **GPIO21** | `/LCD_RES` | Sortie | 0 / 3,3 V | **Reset écran** (`J5`/`J6` pin 5) | |
| **20** | **GPIO22** | `/LCD_BLK` | Sortie PWM | 0 / 3,3 V | **Rétroéclairage écran** (`J5`/`J6` pin 8) | PWM (limiter ≤ 50–70 % la nuit). |
| **12** | **GPIO11** | `/LED_V` | Sortie | 0 / 3,3 V (actif HAUT) | **LED verte** (`LD1`, `R15` 390 Ω) | Indépendante de UART0 (ne clignote plus au boot !). |
| **18** | **GPIO20** | `/LED_R` | Sortie | 0 / 3,3 V (actif HAUT) | **LED rouge** (`LD1`, `R16` 470 Ω) | Indique la chauffe active. |
| **21** | **GPIO23** | `/RELAIS` | Sortie | 0 / 3,3 V (actif HAUT) | **Relais de puissance `RL1`** | Via `R13` 100 Ω, `R14` 4,7 kΩ (tient la grille à ≈ 0,3 V malgré le pull-up interne de 45 kΩ actif pendant le reset), `Q2` AO3400A, `D2` 1N4148W. Hystérésis ±0,2–0,3 °C, **durée mini ON/OFF ≥ 5 min**. |
| **16** | **GPIO18** | `/FP_P` | Entrée dig. | 0 / 3,3 V (actif **BAS**) | **Fil pilote alternance +** (`U4`) | Pull-up `R6` 10 kΩ. |
| **17** | **GPIO19** | `/FP_M` | Entrée dig. | 0 / 3,3 V (actif **BAS**) | **Fil pilote alternance −** (`U5`) | Pull-up `R7` 10 kΩ. |
| **13 / 14** | **GPIO12 / GPIO13** | `/USB_DN`, `/USB_DP` | Bidir. USB | 0–3,3 V | **USB-C natif** (`J1` via `R22`/`R23` 22 Ω) | Programmation + JTAG USB intégré. |
| **25 / 24** | **GPIO16 / GPIO17** | `/UART_TX`, `/UART_RX` | UART0 | 0–3,3 V | **Port programmation `J2`** | Connecteur 6 broches (`3V3, GND, TX, RX, EN, BOOT`) pour flasher sans USB. |
| **3 / 15** | **`EN` / GPIO9** | `/EN`, `/BOOT` | Entrées | 0 / 3,3 V (actif BAS) | **Boutons `SW1` (`RST`) & `SW2` (`BOOT`)** | `R21` 10 kΩ + `C13` 1 µF sur `EN`. Maintenir `BOOT` + appuyer `RST` pour forcer le mode flash USB/UART. |

---

## 3. Décodage du fil pilote 6 ordres (`GPIO18` = FP+, `GPIO19` = FP−)

Les deux entrées sont **actives à l'état BAS** (0 V pendant les impulsions 50 Hz) :

| Ordre fil pilote | `GPIO18` (`/FP_P`, alternance +) | `GPIO19` (`/FP_M`, alternance −) | Fenêtre temporelle |
|---|---|---|---|
| **Confort** | `1` constant | `1` constant | — |
| **Éco** | Impulsions 50 Hz (passe à `0`) | Impulsions 50 Hz (passe à `0`) | Continu |
| **Hors-gel** | `1` constant | Impulsions 50 Hz (passe à `0`) | Continu |
| **Arrêt / Délestage** | Impulsions 50 Hz (passe à `0`) | `1` constant | Continu |
| **Confort −1 °C** | Impulsions 50 Hz (pleine onde) | Impulsions 50 Hz (pleine onde) | **3 s** toutes les 5 min |
| **Confort −2 °C** | Impulsions 50 Hz (pleine onde) | Impulsions 50 Hz (pleine onde) | **7 s** toutes les 5 min |

---

## 4. Périphériques internes du Waveshare ESP32-C6-LCD-1.47

| Périphérique | GPIO ESP32-C6 | Détails |
|---|---|---|
| **Écran TFT 1,47" ST7789** (172 × 320, SPI) | `MOSI=GPIO6`, `SCLK=GPIO7`, `CS=GPIO14`, `DC=GPIO15`, `RST=GPIO21`, `BL=GPIO22` | Rétroéclairage `GPIO22` pilotable en PWM. Décalage contrôleur ST7789 172×320 : `offset_x = 34` (en portrait). |
| **LED RGB WS2812B embarquée** | `GPIO8` | Optionnelle (statut ou éteinte). |
| **Bouton BOOT embarqué** | `GPIO9` | Actif BAS (pull-up interne). |

---

## 5. Contraintes firmware et sécurité

1. **Autonomie complète sans Wi-Fi / sans Home Assistant** : la carte doit réguler seule à partir de `PT1`, `PT2`, `J3` et du fil pilote. Sous ESPHome : `reboot_timeout: 0s` sur `wifi:` et `api:`.
2. **Sécurité active par le relais `RL1` (`GPIO23`)** :
   - ouvrir `RL1` (`GPIO23 = 0`) si la sonde `J3` est absente, débranchée ou hors plage brute `[-10 ; +60 °C]` ;
   - ouvrir `RL1` si la CTN corps `J4` (si présente) dépasse `85 °C` ;
   - activer le watchdog matériel.
3. **Détection logicielle de relais collé** : avec un seul relais, si `RL1` est commandé à `OFF` (`GPIO23 = 0`) depuis plus de ~10–15 min et que la température du corps (`J4`, ou à défaut la température ambiante `J3`) continue d'augmenter (ex. +2 °C sur `J4` ou +1,5 °C sur `J3` au-dessus de la consigne), déclencher une **alerte critique** (écran LCD rouge clignotant + notification Home Assistant). Le limiteur thermique mécanique intégré au radiateur reste la sécurité ultime matérielle.
4. **Spécificités ESPHome sur ESP32-C6** :
   - framework **`esp-idf`** obligatoire ;
   - ne pas nommer l'id du climate `thermostat` (mot réservé → utiliser `regulation`) ;
   - `logger:` sur `hardware_uart: USB_SERIAL_JTAG` (indispensable pour libérer `GPIO16`/`GPIO17` pour les LED).
