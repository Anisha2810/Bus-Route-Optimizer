
@echo off
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Creating Python environment...
    py -m venv .venv
)

echo Installing required libraries...
.venv\Scripts\python.exe -m pip install -r requirements.txt

echo Starting City Bus Route Optimiser...
.venv\Scripts\python.exe -m streamlit run app.py

pause
