@echo off
echo ========================================
echo AgroAI Pro - Quick Start (No Rebuild)
echo ========================================
echo.

echo Starting existing containers...
docker-compose up -d

if %errorlevel% neq 0 (
    echo.
    echo Error: Containers not found or failed to start
    echo Please run docker_build_retry.bat first to build images
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Containers Started!
echo ========================================
echo.
echo Frontend: http://localhost
echo Backend API: http://localhost:8003
echo.
echo To view logs: docker-compose logs -f
echo To stop: docker-compose down
echo.
pause
