@echo off
REM start-venv.bat — abre PowerShell e executa start-venv.ps1 com ExecutionPolicy Bypass
set SCRIPT_DIR=%~dp0
powershell -NoExit -ExecutionPolicy Bypass -Command "& '%SCRIPT_DIR%start-venv.ps1'"
