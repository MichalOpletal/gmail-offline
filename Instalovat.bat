@echo off
chcp 65001 >nul
title Instalace Gmail Offline v64
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0instalovat_gmail_offline_v64.ps1"
if errorlevel 1 (
  echo.
  echo Instalace se nezdarila - poslete prosim snimek obrazovky.
  pause
)
