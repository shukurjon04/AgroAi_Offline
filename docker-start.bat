@echo off
echo ========================================
echo AgroAI Pro - Docker Services
echo ========================================
echo.

echo Eski containerlarni to'xtatish...
docker-compose down

echo.
echo Docker images yaratilmoqda...
docker-compose build

echo.
echo Servislar ishga tushirilmoqda...
docker-compose up -d

echo.
echo ========================================
echo Servislar ishga tushdi!
echo ========================================
echo.
echo Backend:  http://localhost:8003/docs
echo Frontend: http://localhost:3002
echo.
echo Loglarni ko'rish:
echo   docker-compose logs -f backend
echo   docker-compose logs -f frontend
echo.
echo To'xtatish:
echo   docker-compose down
echo.
pause
