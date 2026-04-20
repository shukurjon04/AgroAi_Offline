@echo off
echo ========================================
echo Kaggle API Setup
echo ========================================

REM Create .kaggle directory
if not exist "%USERPROFILE%\.kaggle" mkdir "%USERPROFILE%\.kaggle"

REM Create kaggle.json
echo {"username":"shukurjonboqiyev","key":"KGAT_9efb4ac5f664c345c6cf807e43af41b5"} > "%USERPROFILE%\.kaggle\kaggle.json"

echo.
echo ✅ Kaggle API configured!
echo 📁 Location: %USERPROFILE%\.kaggle\kaggle.json
echo.
echo Testing connection...
kaggle datasets list --page-size 5

echo.
echo ========================================
echo Setup Complete!
echo ========================================
pause
