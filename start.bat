@echo off
setlocal
title Smart Lab Report Analyzer

REM Smart Lab Report Analyzer - Startup Script (Windows)
REM TM471 Final Year Project

echo ============================================================
echo   Smart Lab Report Analyzer - TM471 Project
echo   Starting server...
echo ============================================================
echo.

cd /d "%~dp0"

set "PYTHON_CMD="

REM Prefer the Python launcher on Windows, then fallback to python
py -3 --version >nul 2>&1
if %errorlevel% equ 0 set "PYTHON_CMD=py -3"

if not defined PYTHON_CMD (
    python --version >nul 2>&1
    if %errorlevel% equ 0 set "PYTHON_CMD=python"
)

if not defined PYTHON_CMD (
    echo ERROR: Python is not installed or not added to PATH.
    echo Install Python 3.7 or higher from:
    echo https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo Using Python:
%PYTHON_CMD% --version

if not exist "libs\flask" (
    echo.
    echo Installing dependencies...
    %PYTHON_CMD% -m pip install -r requirements.txt --target libs
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Dependency installation failed.
        pause
        exit /b 1
    )
    echo Dependencies installed successfully.
)

echo.
echo Opening browser at http://localhost:5000
start "" "http://localhost:5000"
echo.
echo Server is running. Keep this window open.
echo Press Ctrl+C to stop the server.
echo.

%PYTHON_CMD% app.py

echo.
echo Server stopped.
pause
