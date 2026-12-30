@echo off
cd /d "%~dp0"
if not exist Windows mkdir Windows
where py >nul 2>nul
if errorlevel 1 (python inventory.py Windows\MyPythonPackages.md) else (py -3 inventory.py Windows\MyPythonPackages.md)
pause
