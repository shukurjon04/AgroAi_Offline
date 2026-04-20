@echo off
echo ========================================
echo Rebuilding Backend with Email Validator
echo ========================================
echo.

echo Step 1: Stopping backend...
docker-compose stop backend

echo.
echo Step 2: Removing old backend container...
docker-compose rm -f backend

echo.
echo Step 3: Building new backend image with standard Dockerfile...
docker build --no-cache -f backend/Dockerfile -t agro-ai-kiro-backend backend/

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo Step 4: Starting backend...
docker-compose up -d backend

echo.
echo Step 5: Waiting for backend to start...
timeout /t 15 /nobreak

echo.
echo Step 6: Checking backend logs...
docker-compose logs --tail=30 backend

echo.
echo ========================================
echo Done! Check status:
echo docker-compose ps
echo ========================================
pause
