@echo off
echo ========================================
echo  Active Product Sales Analysis
echo ========================================
echo.

:: Create virtual environment if missing
if not exist ".venv\Scripts\python.exe" (
    echo [1/3] Creating virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo ERROR: Python not found. Please install Python from https://python.org
        pause
        exit /b 1
    )
) else (
    echo [1/3] Virtual environment already exists. Skipping.
)

:: Install packages
echo [2/3] Installing required packages...
.venv\Scripts\python.exe -m pip install --quiet -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install packages. Check your internet connection.
    pause
    exit /b 1
)

:: Run the analysis
echo [3/3] Running analysis...
echo.
.venv\Scripts\python.exe run.py

pause
