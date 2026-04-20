@echo off
echo ========================================
echo Fast Docker Build with BuildKit Cache
echo ========================================
echo.

REM Enable BuildKit for faster builds
set DOCKER_BUILDKIT=1
set COMPOSE_DOCKER_CLI_BUILD=1

echo Step 1: Stopping existing containers...
docker-compose down

echo.
echo Step 2: Building with cache and parallel downloads...
docker-compose build --parallel --progress=plain

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ========================================
    echo Build failed! Trying alternative method...
    echo ========================================
    echo.
    
    REM Try using the fast Dockerfile
    echo Using Dockerfile.fast with split package installation...
    docker build -f backend/Dockerfile.fast -t agro-ai-kiro-backend backend/
    
    if %ERRORLEVEL% NEQ 0 (
        echo.
        echo ========================================
        echo Alternative build also failed!
        echo ========================================
        echo.
        echo Possible solutions:
        echo 1. Check your internet connection
        echo 2. Try again later (PyPI might be slow)
        echo 3. Use a VPN if PyPI is blocked
        echo 4. Increase Docker memory limit (Settings ^> Resources)
        echo.
        pause
        exit /b 1
    )
)

echo.
echo ========================================
echo Build successful! Starting containers...
echo ========================================
docker-compose up -d

echo.
echo Waiting for services to start...
timeout /t 10 /nobreak

echo.
echo ========================================
echo Checking container status...
echo ========================================
docker-compose ps

echo.
echo ========================================
echo Backend logs (last 50 lines):
echo ========================================
docker-compose logs --tail=50 backend

echo.
echo ========================================
echo Setup complete!
echo ========================================
echo Frontend: http://localhost:3000
echo Backend API: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
pause
