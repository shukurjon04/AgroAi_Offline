@echo off
echo ========================================
echo AgroAI Pro - Tizimni Ishga Tushirish
echo ========================================
echo.

REM Backend ishga tushirish
echo [1/3] Backend ishga tushirilmoqda...
cd backend
start cmd /k "python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"
cd ..
timeout /t 5 /nobreak > nul

REM Frontend ishga tushirish
echo [2/3] Frontend ishga tushirilmoqda...
cd frontend
start cmd /k "npm start"
cd ..

echo.
echo ========================================
echo Tizim ishga tushirildi!
echo ========================================
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Tizimni to'xtatish uchun har ikkala oynani yoping.
echo ========================================
pause
