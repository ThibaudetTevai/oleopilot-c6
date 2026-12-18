#!/bin/bash
# Lance KiBot (modele KDT_Hierarchical_KiBot) dans le conteneur kicad10_auto_full.
# Le dossier Windows monte sur /work est recopie dans /tmp/w (git ne peut pas ecrire ses verrous sur le montage),
# puis les resultats sont recopies dans /work.
SRC=/work
W=/tmp/w
rm -rf "$W" && mkdir -p "$W" && cp -a "$SRC/." "$W/" && rm -rf "$W/.git"
cd "$W" || exit 1
export KIBOT_3D_MODELS=/cache3d
# Bogue de KiBot 1.9.1 : H1 et H2 (empreintes sans symbole) ont un parent_sheet vide, ce qui fait planter
# la netlist de la BOM interactive. Correction limitee a ce conteneur jetable.
sed -i "s/if hasattr(c, 'parent_sheet'):/if getattr(c, 'parent_sheet', None) is not None:/" \
    /usr/lib/python3/dist-packages/kibot/kicad/v5_sch.py
# Bogue de KiBot 1.9.1 avec KiCad 10.0.5 : le schema reecrit par KiBot pour la variante est lu vide par kicad-cli
# (PDF « untitled »). Aucune piece non montee ici : on trace le schema d'origine.
sed -i "s/sch_file = self.save_tmp_sch_if_variant(force=self.title or replaced_images)/sch_file = GS.sch_file/" \
    /usr/lib/python3/dist-packages/kibot/out_any_sch_print.py
mkdir -p ~/.fonts && cp kibot_resources/fonts/*.ttf ~/.fonts/ && fc-cache -f >/dev/null 2>&1
mkdir -p ~/.config/kicad/10.0/colors && cp kibot_resources/colors/Altium_Theme.json ~/.config/kicad/10.0/colors/
git config --global --add safe.directory '*'
git config --global user.email "kibot@localhost"
git config --global user.name "KiBot (local)"
git config --global init.defaultBranch main
git init -q && git add -A && git commit -q -m "OleoPilot C6 V002 (sources)"
chmod +x kibot_launch.sh
./kibot_launch.sh -v CHECKED --version V002 2>&1 | tee kibot_run.log
code=${PIPESTATUS[0]}
for d in STEP HTML Images KiRI Manufacturing Reports Schematic Testing Variants; do
    [ -d "$d" ] && rm -rf "$SRC/$d" && cp -a "$d" "$SRC/"
done
cp -a README.md kibot_run.log index.html "$SRC/" 2>/dev/null
echo "code de sortie : $code"
