@echo off
echo ========================================
echo AgroAI Pro - Backend Server
echo ========================================
echo.
echo Backend ishga tushirilmoqda...
echo URL: http://localhost:8000/docs
echo.
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
