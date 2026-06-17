@echo off
title S2ST Flask Web Application
echo ==================================================
echo     Starting S2ST Flask Web Application ^& Server  
echo ==================================================
cd /d c:\Users\ADMIN\s2st-project

if not exist .venv (
    echo [Error] Virtual environment (.venv) not found.
    pause
    exit /b 1
)

echo [*] Launching browser to http://localhost:5000 ...
start http://localhost:5000

echo [*] Starting Flask backend...
echo Press Ctrl+C in this console to stop the server.
echo --------------------------------------------------
.venv\Scripts\python.exe app.py
