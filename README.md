# OléoPilot C6 — carte de régulation pour radiateur Acova TAÏGA TAQ-100-078-1

Carte de remplacement du boîtier thermostat d'un radiateur à bain d'huile Acova : ESP32-C6 (Wi-Fi, Home Assistant),
relais 16 A, entrée fil pilote opto-isolée, sondes DS18B20 ou CTN, écran LCD 1,47", USB-C. Conçue sous KiCad 10.

> **DANGER — 230 V.** La moitié basse de la carte est au potentiel du secteur. Suivre
> [kicad/Mise-en-service-V002.md](kicad/Mise-en-service-V002.md) et faire relire la carte par une personne qualifiée
> avant toute mise sous tension.

## Ouvrir la carte sur un autre ordinateur

1. Installer **KiCad 10.0** (10.0.8 utilisée ; KiCad 9 ne lit pas ces fichiers) avec les bibliothèques standard,
   **modèles 3D compris** (option cochée par défaut à l'installation).
2. Cloner le dépôt :

   ```text
   git clone https://github.com/ThibaudetTevai/oleopilot-c6.git
   ```

3. Ouvrir `kicad/V002/radiateur-acova.kicad_pro`.

Tout ce qui est propre à la carte est dans `kicad/V002/` :

- la bibliothèque `radiateur` (symboles `radiateur.kicad_sym`, empreintes `radiateur.pretty`), déclarée dans les
  tables du projet avec `${KIPRJMOD}` : rien à installer ;
- les modèles 3D maison (`3d/`) ; les autres viennent de la bibliothèque standard (`${KICAD10_3DMODEL_DIR}`) ;
- les règles d'isolement 230 V / TBTS (`radiateur-acova.kicad_dru`), appliquées par le DRC de KiCad.

## Contenu

| Dossier ou fichier | Contenu |
|---|---|
| `kicad/V002/` | Projet KiCad de la carte V002 : schéma, PCB, bibliothèques, modèles 3D, règles |
| `kicad/production-V002/` | Fabrication JLCPCB (Gerber, BOM, CPL, schéma PDF) : lire `A-LIRE.md` |
| `kicad/achats-V002/` | Liste d'achat, fournisseurs et prix (fiche et classeur), dont le montage maison |
| `kicad/KiBot-V002/` | Documentation générée par KiBot : PDF de fabrication et d'assemblage, 3D, BOM interactive |
| `kicad/Mise-en-service-V002.md` | Liste de mise en service, étape par étape |
| `kicad/design-intake.md` | Dossier de conception : exigences, décisions, contrôles |
| `kicad/outils/` | Scripts : contrôleur de PCB, génération KiBot, liste d'achat (chemins à adapter : voir leurs en-têtes) |
| `esphome/` | Configuration ESPHome ; copier `secrets.exemple.yaml` en `secrets.yaml` (jamais envoyé sur GitHub) |
| `firmware/` | Firmware ESP-IDF de l'ancienne version (carte Waveshare, indice K) : **pas pour la V002** |
| `photos/` | Photos de la carte d'origine |
| `.github/`, `.claude/` | Contexte du projet et agent de revue de PCB pour GitHub Copilot |

## Travailler sur deux ordinateurs

- Avant de commencer : `git pull`. Après : `git add -A`, `git commit -m "ce qui a changé"`, puis `git push`.
- Ne pas modifier la carte en même temps sur les deux ordinateurs : Git ne sait pas fusionner deux versions d'un
  `.kicad_pcb` ou d'un `.kicad_sch`.
- Ne sont pas suivis : réglages locaux de KiCad (`*.kicad_prl`), verrous, sauvegardes automatiques, anciennes
  versions de la carte, `secrets.yaml`.
