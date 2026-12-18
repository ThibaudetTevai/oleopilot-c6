<#
Regenere la documentation KiBot (modele KDT_Hierarchical_KiBot) de la carte, a partir du projet KiCad.
Usage (PowerShell) :
    powershell -ExecutionPolicy Bypass -File generer_kibot.ps1
Prerequis : KiCad 10, Python 3 avec matplotlib, Docker Desktop demarre, image KiBot telechargee,
modele KDT_Hierarchical_KiBot installe dans les modeles utilisateur de KiCad 10.
Le projet source n'est jamais modifie : tout se fait sur une copie dans $Travail.
#>
param(
    [string]$Projet = "G:\OneDrive\Documents\Radiateur-Acova-TAQ-100-078-1\kicad\V002",
    [string]$Sortie = "G:\OneDrive\Documents\Radiateur-Acova-TAQ-100-078-1\kicad\KiBot-V002",
    [string]$Travail = "G:\Outils-KiCad\kibot-V002",
    [string]$Cache3D = "G:\Outils-KiCad\kibot-cache3d",
    [string]$Modele = "G:\OneDrive\Documents\KiCad\10.0\template\KDT_Hierarchical_KiBot",
    [string]$Image = "ghcr.io/inti-cmnb/kicad10_auto_full:1.9.1-2_k10.0.5_d13.2_b4.2.4LTS"
)
$ErrorActionPreference = "Stop"
$ici = Split-Path -Parent $MyInvocation.MyCommand.Path
$kicad = "C:\Program Files\KiCad\10.0\bin"
$demoA3 = "C:\Program Files\KiCad\10.0\share\kicad\demos\microwave\microwave.kicad_pcb"

function Etape($texte) { Write-Host ("== " + $texte) -ForegroundColor Cyan }
# Commandes externes : leur stderr ne doit pas etre traite comme une erreur PowerShell ; on juge sur le code de sortie.
function Lancer([string]$quoi, [scriptblock]$commande) {
    $avant = $ErrorActionPreference; $ErrorActionPreference = "Continue"
    try { & $commande } finally { $ErrorActionPreference = $avant }
    if ($LASTEXITCODE -ne 0) { throw "$quoi : echec (code $LASTEXITCODE)" }
}

Etape "Copie de travail neuve : $Travail"
if (Test-Path $Travail) { Remove-Item $Travail -Recurse -Force }
New-Item -ItemType Directory $Travail | Out-Null
foreach ($f in "radiateur-acova.kicad_pro", "radiateur-acova.kicad_sch", "radiateur-acova.kicad_pcb",
               "radiateur-acova.kicad_dru", "fp-lib-table", "sym-lib-table", "radiateur.kicad_sym") {
    Copy-Item (Join-Path $Projet $f) $Travail
}
Copy-Item (Join-Path $Projet "radiateur.pretty") $Travail -Recurse
Copy-Item (Join-Path $Projet "3d") $Travail -Recurse
foreach ($d in "kibot_yaml", "kibot_resources", "Templates") { Copy-Item (Join-Path $Modele $d) $Travail -Recurse }
Copy-Item (Join-Path $Modele "kibot_launch.sh") $Travail
New-Item -ItemType Directory (Join-Path $Travail "Logos") | Out-Null
New-Item -ItemType Directory $Cache3D -Force | Out-Null

$ancienTemp = $env:TEMP; $ancienTmp = $env:TMP
$env:TEMP = "G:\Outils-KiCad\tmp"; $env:TMP = "G:\Outils-KiCad\tmp"
try {
    Etape "Schema reecrit par KiCad (jonctions avec couleur, lisibles par KiBot)"
    Lancer "kicad-cli sch upgrade" { & "$kicad\kicad-cli.exe" sch upgrade --force (Join-Path $Travail "radiateur-acova.kicad_sch") }

    Etape "Carte : page A3, calques et groupes de documentation, cotes"
    Lancer "preparer_copie_kibot.py" { & "$kicad\python.exe" -X utf8 (Join-Path $ici "preparer_copie_kibot.py") `
        (Join-Path $Travail "radiateur-acova.kicad_pcb") (Join-Path $Modele "KDT_Hierarchical_KiBot.kicad_pcb") $demoA3 }
} finally {
    $env:TEMP = $ancienTemp; $env:TMP = $ancienTmp
}

Etape "Configuration KiBot, notes, README et logo"
Lancer "configurer_kibot.py" { & python -X utf8 (Join-Path $ici "configurer_kibot.py") $Travail $ici }
Lancer "logo_oleopilot.py" { & python -X utf8 (Join-Path $ici "logo_oleopilot.py") (Join-Path $Travail "Logos\oleopilot_logo.png") }

Etape "KiBot dans Docker ($Image)"
Lancer "docker run" { & docker run --rm -v "${Travail}:/work" -v "${Cache3D}:/cache3d" --entrypoint /bin/bash $Image /work/lancer_kibot.sh }
$journal = Get-Content (Join-Path $Travail "kibot_run.log") -Raw
if ($journal -match "Traceback") { throw "Erreur Python dans KiBot : voir $Travail\kibot_run.log" }
if ($journal -notmatch "Results webpage in HTML format") { throw "KiBot n'est pas alle au bout : voir $Travail\kibot_run.log" }

Etape "Resultats copies dans $Sortie (A-LIRE.md conserve)"
$aLire = Join-Path $Sortie "A-LIRE.md"
$texteALire = if (Test-Path $aLire) { [System.IO.File]::ReadAllText($aLire) } else { $null }
if (Test-Path $Sortie) { Remove-Item $Sortie -Recurse -Force }
New-Item -ItemType Directory $Sortie | Out-Null
foreach ($d in "Manufacturing", "Schematic", "Images", "STEP", "HTML", "Reports", "Testing", "KiRI", "Logos") {
    if (Test-Path (Join-Path $Travail $d)) { Copy-Item (Join-Path $Travail $d) $Sortie -Recurse }
}
foreach ($f in "README.md", "index.html", "kibot_run.log") {
    if (Test-Path (Join-Path $Travail $f)) { Copy-Item (Join-Path $Travail $f) $Sortie }
}
if ($texteALire) { [System.IO.File]::WriteAllText($aLire, $texteALire, (New-Object System.Text.UTF8Encoding($false))) }
$n = (Get-ChildItem $Sortie -Recurse -File | Measure-Object).Count
Write-Host ("Termine : $n fichiers dans $Sortie") -ForegroundColor Green
