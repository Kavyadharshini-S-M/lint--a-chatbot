@echo off
echo Starting Lint...
call venv\Scripts\activate.bat
venv\Scripts\streamlit run app.py
pause
