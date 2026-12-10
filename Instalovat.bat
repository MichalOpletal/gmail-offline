@echo off
chcp 65001 >nul
title Instalace Gmail Offline v61
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0instalovat_gmail_offline_v61.ps1"
if errorlevel 1 (
  echo.
  echo Instalace se nezdarila - poslete prosim snimek obrazovky.
  pause
)
