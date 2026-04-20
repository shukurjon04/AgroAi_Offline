@echo off
REM AgroAI Pro - Tezkor ishga tushirish

echo ================================
echo AgroAI Pro - Quick Start
echo ================================
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Python topilmadi!
    echo Iltimos Python 3.11+ o'rnating: https://python.org
    pause
    exit /b 1
)

REM Check Docker
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Docker topilmadi!
    echo Iltimos Docker Desktop o'rnating: https://docker.com
    pause
    exit /b 1
)

echo + Python va Docker topildi
echo.

REM Create directories
echo Papkalar yaratilmoqda...
if not exist "ai-training\models" mkdir ai-training\models
if not exist "ai-training\datasets" mkdir ai-training\datasets
if not exist "ai-training\logs" mkdir ai-training\logs
if not exist "backend\ai_models\trained" mkdir backend\ai_models\trained

REM Install Python dependencies
echo.
echo Python kutubxonalari o'rnatilmoqda...
cd ai-training
pip install -r requirements.txt
cd ..

REM Start Docker services
echo.
echo Docker servislar ishga tushirilmoqda...
docker-compose up -d

echo.
echo ================================
echo + Tayyor!
echo ================================
echo.
echo Backend API: http://localhost:8000/docs
echo Frontend: http://localhost:3000
echo.
echo Keyingi qadamlar:
echo 1. AI modellarni o'qitish: scripts\train_all_models.bat
echo 2. Kaggle API sozlash: scripts\setup_kaggle.bat
echo.
echo MUHIM: Agar training paytida xotira muammosi bo'lsa:
echo - TRAINING_GUIDE.md da optimizatsiya yo'riqnomasini ko'ring
echo - Batch size va image size kamaytirilgan
echo.
pause
