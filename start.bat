@echo off
chcp 65001 > nul
echo.
echo ====================================
echo    🎲 MEU RPG ASSISTANT 🎲
echo ====================================
echo.

REM Cria pastas necessárias
if not exist "saves\" mkdir saves saves\personagens saves\magias saves\autosave
if not exist "assets\" mkdir assets assets\icons assets\fonts
if not exist "logs\" mkdir logs

echo ✅ Pastas verificadas
echo.

echo Iniciando aplicação...
echo Aguarde alguns segundos...
echo.

py main.py

if errorlevel 1 (
    echo.
    echo ❌ O programa encontrou um erro!
    echo.
) else (
    echo.
    echo ✅ Programa finalizado!
    echo.
)

pause