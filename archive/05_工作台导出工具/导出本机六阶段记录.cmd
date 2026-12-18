@echo off
setlocal
cd /d "%~dp0"
py -3 -c "import sqlite3" >nul 2>&1
if errorlevel 1 goto python
py -3 -X utf8 export_records.py
goto done
:python
python -X utf8 export_records.py
:done
pause
