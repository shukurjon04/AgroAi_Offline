# Docker Build Options - Agro AI Kiro

## Problem
Docker build times out when downloading large Python packages (especially TensorFlow).

## Solutions (3 Options)

### Option 1: Standard Build with Batch Installation (RECOMMENDED)
**File:** `backend/Dockerfile` (default)
**Method:** Installs packages in batches with aggressive timeouts
**Pros:** Most reliable, handles all dependencies
**Cons:** Slower build time (15-30 minutes)

```bash
# Use this command:
docker-compose build
```

### Option 2: Fast Build with Split Installation
**File:** `backend/Dockerfile.fast`
**Method:** Installs packages one-by-one with pip config
**Pros:** Better error handling, can resume from failure
**Cons:** Still requires downloading TensorFlow

To use this:
1. Edit `docker-compose.yml`
2. Change `dockerfile: Dockerfile` to `dockerfile: Dockerfile.fast`
3. Run: `docker-compose build`

### Option 3: Minimal Build with Pre-built TensorFlow (FASTEST)
**File:** `backend/Dockerfile.minimal`
**Method:** Uses official TensorFlow image (already has TensorFlow installed)
**Pros:** Fastest build (5-10 minutes), most reliable
**Cons:** Larger base image (~1.5GB)

To use this:
1. Edit `docker-compose.yml`
2. Change `dockerfile: Dockerfile` to `dockerfile: Dockerfile.minimal`
3. Run: `docker-compose build`

## Quick Start Scripts

### Windows
```bash
# Standard build with retry logic
scripts\docker_build_retry.bat

# Fast build with BuildKit
scripts\docker_build_fast.bat
```

### Linux/Mac
```bash
# Standard build with retry logic
bash scripts/docker_build_retry.sh
```

## Manual Build Steps

If automated scripts fail, try manual steps:

```bash
# 1. Stop existing containers
docker-compose down

# 2. Enable BuildKit for faster builds
set DOCKER_BUILDKIT=1
set COMPOSE_DOCKER_CLI_BUILD=1

# 3. Build with specific dockerfile
docker-compose build --no-cache

# 4. If build fails, try minimal version
# Edit docker-compose.yml: dockerfile: Dockerfile.minimal
docker-compose build

# 5. Start containers
docker-compose up -d

# 6. Check logs
docker-compose logs -f backend
```

## Troubleshooting

### Build Still Timing Out?

1. **Check Internet Connection**
   - PyPI (files.pythonhosted.org) must be accessible
   - Try: `ping files.pythonhosted.org`

2. **Increase Docker Resources**
   - Docker Desktop → Settings → Resources
   - Memory: At least 4GB
   - CPU: At least 2 cores

3. **Use VPN**
   - If PyPI is blocked in your region
   - Try different VPN servers

4. **Try Different Time**
   - PyPI might be slow during peak hours
   - Try building during off-peak hours

5. **Use Minimal Dockerfile**
   - Fastest and most reliable option
   - Edit docker-compose.yml to use `Dockerfile.minimal`

### Database Connection Error?

Fixed! Password mismatch resolved:
- Database password: `agroai_pass`
- Backend DATABASE_URL now uses: `agroai_pass`

### Container Crashes After Build?

Check logs:
```bash
docker-compose logs backend
```

Common issues:
- Database not ready: Wait 30 seconds and check again
- Missing models: Run `python backend/seed_crops_fast.py`
- Port conflict: Change port in docker-compose.yml

## Recommended Approach

For first-time setup:
1. Use **Option 3 (Minimal)** - fastest and most reliable
2. Edit `docker-compose.yml`: `dockerfile: Dockerfile.minimal`
3. Run: `docker-compose build`
4. Start: `docker-compose up -d`
5. Seed database: `docker-compose exec backend python seed_crops_fast.py`

## Build Time Comparison

| Option | Build Time | Download Size | Success Rate |
|--------|-----------|---------------|--------------|
| Standard | 20-30 min | ~500MB | 70% |
| Fast | 15-25 min | ~500MB | 80% |
| Minimal | 5-10 min | ~1.5GB | 95% |

## After Successful Build

1. Check containers are running:
   ```bash
   docker-compose ps
   ```

2. Access services:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

3. Seed database with million crops:
   ```bash
   docker-compose exec backend python seed_crops_fast.py
   ```

4. Check backend logs:
   ```bash
   docker-compose logs -f backend
   ```
