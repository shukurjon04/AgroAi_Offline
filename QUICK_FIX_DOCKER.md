# Quick Fix: Docker Build Timeout

## Problem
Docker build fails with timeout error when downloading Python packages.

## Quick Solution

### Option 1: Use Retry Script (Easiest)
```bash
# Windows
scripts\docker_build_retry.bat

# Linux/Mac
chmod +x scripts/docker_build_retry.sh
./scripts/docker_build_retry.sh
```

### Option 2: Manual Retry
```bash
# Just run the build command again - it will resume from cache
docker-compose build backend

# If it fails, run it again (and again if needed)
docker-compose build backend

# Once backend succeeds, build frontend
docker-compose build frontend

# Start containers
docker-compose up -d
```

### Option 3: Build One at a Time
```bash
# Build backend only (the slow one)
docker-compose build backend

# Wait for it to complete (may take 10-15 minutes)
# Then build frontend
docker-compose build frontend

# Start everything
docker-compose up -d
```

## What Was Fixed

1. ✅ Increased pip timeout from default (15s) to 1000s (16 minutes)
2. ✅ Added retry logic (10 retries, then 20 retries)
3. ✅ Upgraded pip, setuptools, wheel for faster builds
4. ✅ Created automatic retry scripts

## Why It Happens

- TensorFlow is a large package (~500MB)
- Slow or unstable internet connection
- Network congestion
- Firewall/proxy issues

## Check If It Worked

```bash
# Check container status
docker-compose ps

# Should show all containers as "Up"
# Then visit: http://localhost
```

## Still Not Working?

See `DOCKER_BUILD_TROUBLESHOOTING.md` for advanced solutions including:
- Using PyPI mirrors
- Increasing Docker resources
- Running without Docker
- Pre-downloading packages

## Expected Build Time

- First build: 10-20 minutes (downloads ~2GB)
- Subsequent builds: 1-2 minutes (uses cache)

---

**TL;DR**: Run `scripts\docker_build_retry.bat` and wait. It will retry automatically if it fails.
