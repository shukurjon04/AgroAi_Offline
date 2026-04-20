@echo off
echo ========================================
echo AgroAI Pro - Docker Build with Retry
echo ========================================
echo.

echo Building backend image (this may take 10-15 minutes)...
echo.

:retry_backend
docker-compose build backend
if %errorlevel% neq 0 (
    echo.
    echo Backend build failed. Retrying in 5 seconds...
    timeout /t 5 /nobreak
    goto retry_backend
)

echo.
echo Backend built successfully!
echo.

echo Building frontend image...
docker-compose build frontend
if %errorlevel% neq 0 (
    echo.
    echo Frontend build failed. Retrying...
    timeout /t 5 /nobreak
    docker-compose build frontend
)

echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.
echo Starting containers...
docker-compose up -d

echo.
echo Containers started!
echo Visit http://localhost to access the application
echo.
pause
