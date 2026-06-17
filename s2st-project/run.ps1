# S2ST Execution Script for Windows PowerShell

Write-Host "--- Starting S2ST Pipeline ---" -ForegroundColor Cyan

# 1. Check if virtual environment exists
if (-not (Test-Path ".venv")) {
    Write-Host "[!] Virtual environment not found. Please run: python -m venv .venv" -ForegroundColor Yellow
    exit
}

# 2. Activate environment and run scripts
Write-Host "[*] Activating virtual environment..." -ForegroundColor Gray
& .\.venv\Scripts\Activate.ps1

Write-Host "[*] Generating sample audio..." -ForegroundColor Gray
python make_sample.py

Write-Host "[*] Running cascade translation..." -ForegroundColor Green
python src/train_cascade.py

Write-Host "--- Execution Complete ---" -ForegroundColor Cyan
