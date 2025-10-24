@echo off
REM Drag and drop a .twbx file onto this batch file
python "%~dp0twbx-to-xml.py" "%~1"
pause
