@echo off
echo ========================================
echo Installing email-validator in backend
echo ========================================
echo.

echo Installing email-validator...
docker-compose exec backend pip install email-validator

echo.
echo Restarting backend...
docker-compose restart backend

echo.
echo Waiting for backend to start...
timeout /t 10 /nobreak

echo.
echo Checking backend logs...
docker-compose logs --tail=20 backend

echo.
echo ========================================
echo Done! Check if backend is running:
echo docker-compose ps
echo ========================================
pause
