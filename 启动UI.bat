@echo off
python --version
if errorlevel 1 (
    echo Python not found
    pause
    exit
)
pip install -r requirements.txt
python ui.py
pause
