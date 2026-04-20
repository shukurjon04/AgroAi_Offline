@echo off
REM Barcha modellarni o'qitish - Windows

echo AgroAI Pro - Model Training
echo ===========================
echo.

REM Get root directory
cd ..

REM Disease Detection
echo 1. Disease Detection CNN o'qitilmoqda...
cd ai-training\disease_detection
python train_cnn.py
if %errorlevel% equ 0 (
    echo + Disease model tayyor
) else (
    echo X Disease model xatolik
)
cd ..\..

REM Yield Forecast
echo.
echo 2. Yield Forecast LSTM o'qitilmoqda...
cd ai-training\yield_forecast
python train_lstm.py
if %errorlevel% equ 0 (
    echo + Yield model tayyor
) else (
    echo X Yield model xatolik
)
cd ..\..

REM Crop Decision
echo.
echo 3. Crop Decision MCDM o'qitilmoqda...
cd ai-training\crop_decision
python train_mcdm.py
if %errorlevel% equ 0 (
    echo + Decision model tayyor
) else (
    echo X Decision model xatolik
)
cd ..\..

echo.
echo ===========================
echo Training tugadi!
echo Modellar: ai-training\models\
pause
