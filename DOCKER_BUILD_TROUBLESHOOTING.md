# Docker Build Troubleshooting Guide

## Issue: Network Timeout During pip Install

### Problem
```
ReadTimeoutError: HTTPSConnectionPool(host='files.pythonhosted.org', port=443): Read timed out.
```

This happens when downloading large Python packages (especially TensorFlow) over slow or unstable internet connections.

### Solutions (Try in Order)

#### Solution 1: Use Retry Script (Recommended)
```bash
# Windows
scripts\docker_build_retry.bat

# Linux/Mac
chmod +x scripts/docker_build_retry.sh
./scripts/docker_build_retry.sh
```

This script automatically retries the build if it fails.

#### Solution 2: Build Backend Separately
```bash
# Build only backend (the problematic one)
docker-compose build backend

# If it fails, try again - it will resume from cache
docker-compose build backend

# Once backend succeeds, build frontend
docker-compose build frontend

# Start all containers
docker-compose up -d
```

#### Solution 3: Increase Docker Resources
1. Open Docker Desktop
2. Go to Settings → Resources
3. Increase:
   - Memory: 4GB minimum (8GB recommended)
   - CPUs: 2 minimum (4 recommended)
4. Apply & Restart
5. Try building again

#### Solution 4: Use PyPI Mirror (For Slow Connections)
Edit `backend/Dockerfile` and add before pip install:
```dockerfile
RUN pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
# Or use: https://mirrors.aliyun.com/pypi/simple/
```

#### Solution 5: Pre-download Wheels
```bash
# Download packages locally first
cd backend
pip download -r requirements.txt -d wheels/

# Then modify Dockerfile to copy and install from local wheels
```

#### Solution 6: Build Without Cache
```bash
# Force rebuild from scratch
docker-compose build --no-cache backend
```

#### Solution 7: Use Pre-built Image (Advanced)
Create a base image with all dependencies:
```dockerfile
# Dockerfile.base
FROM python:3.11-slim
RUN pip install tensorflow==2.20.0 scikit-learn==1.3.2 pandas==2.1.3
# ... other heavy packages
```

Build once:
```bash
docker build -f Dockerfile.base -t agroai-base .
```

Then modify main Dockerfile to use it:
```dockerfile
FROM agroai-base
# ... rest of your Dockerfile
```

### Current Dockerfile Improvements

The Dockerfile has been updated with:
- ✅ Increased timeout: 1000 seconds (16 minutes)
- ✅ Retry logic: 10 retries on first attempt, 20 on second
- ✅ Fallback mechanism: tries twice with different settings
- ✅ Upgraded pip, setuptools, wheel for faster builds

### Monitoring Build Progress

To see detailed build logs:
```bash
# Watch build progress
docker-compose build backend --progress=plain

# Or with more details
DOCKER_BUILDKIT=0 docker-compose build backend
```

### Alternative: Run Without Docker

If Docker continues to fail, you can run the application locally:

#### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8003
```

#### Frontend
```bash
cd frontend
npm install
npm start
```

#### Database
Use a local PostgreSQL installation or a cloud database.

### Network-Specific Issues

#### Behind Corporate Proxy
```bash
# Set proxy in Docker
docker build --build-arg HTTP_PROXY=http://proxy:port \
             --build-arg HTTPS_PROXY=http://proxy:port \
             backend
```

#### Firewall Issues
- Ensure ports 443 (HTTPS) and 80 (HTTP) are not blocked
- Check if `files.pythonhosted.org` is accessible
- Try: `ping files.pythonhosted.org`

### Success Indicators

Build is successful when you see:
```
✔ Container agro-ai-kiro-backend-1   Started
✔ Container agro-ai-kiro-frontend-1  Started
✔ Container agro-ai-kiro-db-1        Started
```

Check with:
```bash
docker-compose ps
```

All containers should show "Up" status.

### Getting Help

If none of these solutions work:
1. Check your internet connection speed
2. Try building during off-peak hours
3. Consider using a VPN if regional restrictions apply
4. Share the full error log for more specific help

### Quick Reference

| Command | Purpose |
|---------|---------|
| `docker-compose build` | Build all images |
| `docker-compose build backend` | Build only backend |
| `docker-compose up -d` | Start containers |
| `docker-compose down` | Stop containers |
| `docker-compose logs -f` | View logs |
| `docker-compose ps` | Check status |
| `docker system prune -a` | Clean up (frees space) |

---

## Current Status

The Dockerfile has been optimized with:
- Extended timeouts (1000-2000 seconds)
- Automatic retry mechanism
- Better error handling

**Next Step**: Run `scripts\docker_build_retry.bat` to build with automatic retries.
