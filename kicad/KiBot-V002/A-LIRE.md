# Documentation KiBot de la carte OléoPilot C6 (V002)

Dossier généré par [KiBot](https://kibot.readthedocs.io) 1.9.1 avec le modèle
[KDT_Hierarchical_KiBot](https://github.com/nguyen-v/KDT_Hierarchical_KiBot), adapté à KiCad 10 et à cette carte.
Source : `..\V002\` (carte enregistrée le 18/12/2026 à 13 h 06). Le projet source n'est pas modifié : KiBot
travaille sur une copie.

> **Pour commander chez JLCPCB, utiliser [`..\production-V002\`](../production-V002/A-LIRE.md)** : sa BOM et son CPL ont
> été vérifiés pièce par pièce. Les fichiers de fabrication de ce dossier servent de documentation. Son CPL n'a pas
> les corrections de rotation JLCPCB, et ses coordonnées partent du coin bas gauche de la carte.

## Contenu

| Fichier | Contenu |
|---|---|
| [index.html](index.html) | Page web de navigation dans tous les fichiers (à ouvrir dans un navigateur) |
| [README.md](README.md) | Présentation de la carte : vues 3D, caractéristiques |
| `Manufacturing\Fabrication\radiateur-acova-fabrication.pdf` | Document de fabrication A3, 8 pages : face avant et notes, empilage, face arrière, plan de perçage et tableau, points de test (dessus, dessous), couches de cuivre |
| `Manufacturing\Assembly\radiateur-acova-assembly.pdf` | Document d'assemblage A3, 4 pages : vues 3D, photos 3D sans antenne (dessus et 3/4, avec et sans écran), montage dessus (nombre de composants, notes), montage dessous |
| `Manufacturing\Assembly\` | BOM CSV, BOM HTML, BOM interactive (`…-ibom.html`), fichier de position, notes d'assemblage |
| `Manufacturing\Fabrication\` | Gerber, perçages, ODB++, ZIP de fabrication, tableaux de perçage, notes de fabrication |
| `Schematic\radiateur-acova-schematic.pdf` | Schéma (thème « Altium ») |
| `Images\` | Rendus 3D : dessus, dessous, vues inclinées, et 4 photos sans antenne (`…-photo_*`, avec et sans écran) |
| `STEP\radiateur-acova.step` | Modèle 3D complet de la carte |
| `Reports\` | Rapports ERC et DRC (HTML et texte) |
| `Testing\Testpoints\` | Liste des points de test TP1 à TP3, avec coordonnées |
| `KiRI\` | Comparaison visuelle entre versions (une seule version pour l'instant) |

Cartouche : projet **OléoPilot**, carte **OléoPilot C6**, société E-media, conception Tevaï THIBAUDET,
révision V002. Notes de fabrication (en anglais, pour le fabricant) : IPC-6012 classe 2, FR-4 UL94V-0 Tg 130 °C
minimum, cuivre 35 µm, **HASL sans plomb**, fente d'isolement 230 V à ne pas combler. À modifier dans
`..\outils\kibot\configurer_kibot.py` si besoin.

## Régénérer après une modification de la carte

1. Démarrer Docker Desktop.
2. Dans PowerShell :
   `powershell -ExecutionPolicy Bypass -File "G:\OneDrive\Documents\Radiateur-Acova-TAQ-100-078-1\kicad\outils\kibot\generer_kibot.ps1"`
3. Environ 5 minutes. Le dossier est recréé ; cette notice est conservée.

Ce qu'il faut savoir :
- Le modèle KDT est installé dans tes modèles KiCad 10 (`Documents\KiCad\10.0\template\KDT_Hierarchical_KiBot`),
  avec son thème de couleurs « Altium_Theme ». Il est prévu pour KiCad 8 et 9 : `generer_kibot.ps1` l'adapte à
  chaque génération.
- L'image Docker `ghcr.io/inti-cmnb/kicad10_auto_full` (KiBot 1.9.1, KiCad 10.0.5) occupe 5,4 Go sur C:.
- Trois défauts de KiBot 1.9.1 sont contournés :
  - les jonctions du schéma sans couleur : le schéma est réécrit par KiCad ;
  - H1 et H2, trous sans symbole, faisaient planter la BOM interactive ;
  - le schéma réécrit pour la variante sortait vide. Ces deux corrections sont appliquées dans le conteneur
    jetable seulement.
