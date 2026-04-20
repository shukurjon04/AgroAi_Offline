@echo off
REM Kaggle API setup script for Windows

echo Kaggle API Setup
echo ================
echo.
echo 1. Kaggle.com ga kiring
echo 2. Account - API - Create New API Token
echo 3. kaggle.json faylini yuklab oling
echo.

REM Create .kaggle directory
if not exist "%USERPROFILE%\.kaggle" mkdir "%USERPROFILE%\.kaggle"

REM Check if kaggle.json exists
if exist "kaggle.json" (
    echo kaggle.json topildi, ko'chirilmoqda...
    copy kaggle.json "%USERPROFILE%\.kaggle\"
    echo + Kaggle API sozlandi!
) else (
    echo X kaggle.json topilmadi
    echo Iltimos kaggle.json faylini shu papkaga joylashtiring
    exit /b 1
)

REM Test
echo.
echo Test qilinmoqda...
kaggle datasets list --page-size 5

if %errorlevel% equ 0 (
    echo + Kaggle API ishlayapti!
) else (
    echo X Xatolik: Kaggle API ishlamayapti
    exit /b 1
)
