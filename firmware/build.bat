@echo off
setlocal
set IDF_PYTHON_ENV_PATH=%USERPROFILE%\.espressif\python_env\idf5.4_py3.11_env
set PATH=%IDF_PYTHON_ENV_PATH%\Scripts;%PATH%
call "%USERPROFILE%\esp\v5.4.1\esp-idf\export.bat" >nul
if errorlevel 1 exit /b 1

rem Compilation et cache hors OneDrive (il verrouille les fichiers de ninja) et sur G: (C: presque plein)
set BUILD_DIR=G:\Outils-ESPHome\build-firmware-natif
set CCACHE_DIR=G:\Outils-ESPHome\ccache
cd /d "%~dp0"
if "%~1"=="" (
    idf.py -B "%BUILD_DIR%" set-target esp32c6
    if errorlevel 1 exit /b 1
    set ARGS=build
) else (
    set ARGS=%*
)

rem Un antivirus verrouille parfois un fichier de ninja un court instant : ninja reprend ou il s'est arrete
set ESSAI=1
:essai
idf.py -B "%BUILD_DIR%" %ARGS%
if not errorlevel 1 exit /b 0
if %ESSAI% geq 3 exit /b 1
set /a ESSAI+=1
echo *** Echec, nouvel essai %ESSAI%/3 ***
goto essai
