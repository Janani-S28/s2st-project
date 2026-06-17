# Run the S2ST Flask Backend Server and Open the Browser

Write-Host "==================================================" -ForegroundColor Cyan
Write-Host "    Starting S2ST Flask Web Application & Server  " -ForegroundColor Cyan
Write-Host "==================================================" -ForegroundColor Cyan

# Ensure we are in the correct directory
$ProjectDir = "c:\Users\ADMIN\s2st-project"
Set-Location $ProjectDir

# 1. Verify virtual environment
if (-not (Test-Path ".venv")) {
    Write-Host "[Error] Virtual environment not found. Please set it up first." -ForegroundColor Red
    exit 1
}

# 2. Start the server and launch the browser
Write-Host "[*] Launching browser to http://localhost:5000 ..." -ForegroundColor Yellow
Start-Process "http://localhost:5000"

Write-Host "[*] Starting Flask backend..." -ForegroundColor Green
Write-Host "    Press Ctrl+C in this terminal to stop the server." -ForegroundColor Gray
Write-Host "--------------------------------------------------" -ForegroundColor DarkGray

& ".\.venv\Scripts\python.exe" "app.py"
