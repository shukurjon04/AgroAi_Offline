@echo off
REM Environment Setup Script for Windows
echo ============================================================
echo AgroAI Pro - Environment Setup
echo ============================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Run Python setup script
python scripts\setup_env.py

pause
