@echo off
setlocal enabledelayedexpansion

echo ========================================
echo Agro AI Kiro - Automatic Build
echo ========================================
echo.
echo This script will try multiple build methods
echo until one succeeds.
echo.

REM Stop existing containers
echo Stopping existing containers...
docker-compose down
echo.

REM Method 1: Try minimal build (fastest and most reliable)
echo ========================================
echo Method 1: Minimal Build (Pre-built TensorFlow)
echo ========================================
echo This is the fastest method (5-10 minutes)
echo.

docker build -f backend/Dockerfile.minimal -t agro-ai-kiro-backend backend/

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✓ Minimal build succeeded!
    goto BUILD_FRONTEND
)

echo.
echo ✗ Minimal build failed. Trying next method...
echo.
timeout /t 3 /nobreak

REM Method 2: Try fast build
echo ========================================
echo Method 2: Fast Build (Split Installation)
echo ========================================
echo.

docker build -f backend/Dockerfile.fast -t agro-ai-kiro-backend backend/

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✓ Fast build succeeded!
    goto BUILD_FRONTEND
)

echo.
echo ✗ Fast build failed. Trying next method...
echo.
timeout /t 3 /nobreak

REM Method 3: Try standard build
echo ========================================
echo Method 3: Standard Build (Batch Installation)
echo ========================================
echo.

docker build -f backend/Dockerfile -t agro-ai-kiro-backend backend/

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✓ Standard build succeeded!
    goto BUILD_FRONTEND
)

echo.
echo ========================================
echo All build methods failed!
echo ========================================
echo.
echo Possible issues:
echo 1. Internet connection problems
echo 2. PyPI (files.pythonhosted.org) is blocked or slow
echo 3. Docker has insufficient resources
echo 4. Firewall blocking downloads
echo.
echo Solutions:
echo 1. Check internet: ping files.pythonhosted.org
echo 2. Increase Docker memory to 4GB+ (Settings ^> Resources)
echo 3. Try using a VPN
echo 4. Try again during off-peak hours
echo 5. Check Docker logs: docker logs ^<container_id^>
echo.
pause
exit /b 1

:BUILD_FRONTEND
echo.
echo ========================================
echo Building Frontend...
echo ========================================
docker-compose build frontend

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Frontend build failed!
    echo Check frontend/Dockerfile for issues.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Starting All Services...
echo ========================================
docker-compose up -d

echo.
echo Waiting for services to start...
timeout /t 15 /nobreak

echo.
echo ========================================
echo Container Status:
echo ========================================
docker-compose ps

echo.
echo ========================================
echo Backend Logs (last 30 lines):
echo ========================================
docker-compose logs --tail=30 backend

echo.
echo ========================================
echo Build Complete! 🎉
echo ========================================
echo.
echo Services are running:
echo - Frontend: http://localhost:3000
echo - Backend API: http://localhost:8000
echo - API Docs: http://localhost:8000/docs
echo - Database: localhost:5432
echo.
echo Next steps:
echo 1. Seed database with million crops:
echo    docker-compose exec backend python seed_crops_fast.py
echo.
echo 2. Check backend logs:
echo    docker-compose logs -f backend
echo.
echo 3. Access the app:
echo    Open http://localhost:3000 in your browser
echo.
pause
