@echo off
setlocal
set PY=%USERPROFILE%\.espressif\python_env\idf5.4_py3.11_env\Scripts\python.exe
set PORT=%~1
if "%PORT%"=="" set PORT=COM5

echo ============================================================
echo  Restauration integrale (4 Mo) du firmware d'origine ESP32-C6
echo  Port : %PORT%
echo ============================================================
"%PY%" -m esptool --chip esp32c6 -p %PORT% -b 460800 --before default_reset --after hard_reset write_flash --flash_mode dio --flash_size 4MB --flash_freq 80m 0x0 "%~dp0esp32c6-original-4MB-20261213.bin"
if errorlevel 1 (
    echo ECHEC de la restauration. Verifiez le port COM.
    pause
    exit /b 1
)
echo Restauration terminee avec succes !
pause
