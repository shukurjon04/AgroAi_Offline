@echo off
echo ========================================
echo Agro AI Kiro - Minimal Build (FASTEST)
echo ========================================
echo.
echo This uses pre-built TensorFlow image
echo Build time: 5-10 minutes
echo.

REM Stop existing containers
echo Step 1: Stopping existing containers...
docker-compose down

echo.
echo Step 2: Building backend with minimal Dockerfile...
docker build -f backend/Dockerfile.minimal -t agro-ai-kiro-backend backend/

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ========================================
    echo Build failed!
    echo ========================================
    echo.
    echo Please check:
    echo 1. Docker is running
    echo 2. Internet connection is stable
    echo 3. Docker has enough resources (4GB RAM minimum)
    echo.
    pause
    exit /b 1
)

echo.
echo Step 3: Building frontend...
docker-compose build frontend

echo.
echo Step 4: Starting all services...
docker-compose up -d

echo.
echo Step 5: Waiting for services to start...
timeout /t 15 /nobreak

echo.
echo ========================================
echo Checking container status...
echo ========================================
docker-compose ps

echo.
echo ========================================
echo Backend logs:
echo ========================================
docker-compose logs --tail=30 backend

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Services:
echo - Frontend: http://localhost:3000
echo - Backend API: http://localhost:8000
echo - API Docs: http://localhost:8000/docs
echo.
echo Next steps:
echo 1. Seed database: docker-compose exec backend python seed_crops_fast.py
echo 2. Check logs: docker-compose logs -f backend
echo.
pause
