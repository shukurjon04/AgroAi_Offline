# Quick Build Fix - Docker Timeout

## The Problem
Docker build times out downloading TensorFlow packages.

## The Solution (Choose One)

### 🚀 FASTEST - Use Pre-built TensorFlow Image (RECOMMENDED)

**One command:**
```bash
scripts\build_minimal.bat
```

**Or manually:**
1. Edit `docker-compose.yml`
2. Find line: `dockerfile: Dockerfile`
3. Change to: `dockerfile: Dockerfile.minimal`
4. Run: `docker-compose build`

**Why this works:** Uses official TensorFlow image that already has TensorFlow installed. Only installs FastAPI and other small packages.

---

### 🔧 ALTERNATIVE - Batch Installation

**One command:**
```bash
scripts\docker_build_fast.bat
```

**Or manually:**
1. Edit `docker-compose.yml`
2. Find line: `dockerfile: Dockerfile`
3. Change to: `dockerfile: Dockerfile.fast`
4. Run: `docker-compose build`

**Why this works:** Installs packages one-by-one with long timeouts and retries.

---

### ⚡ QUICK FIX - Just Increase Timeout

Keep current Dockerfile, just rebuild:
```bash
docker-compose build --no-cache
```

If it fails again, use one of the options above.

---

## After Build Succeeds

1. **Start containers:**
   ```bash
   docker-compose up -d
   ```

2. **Check status:**
   ```bash
   docker-compose ps
   ```

3. **Seed database:**
   ```bash
   docker-compose exec backend python seed_crops_fast.py
   ```

4. **Access app:**
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8000/docs

---

## Still Having Issues?

### Check Docker Resources
- Docker Desktop → Settings → Resources
- Memory: 4GB minimum
- CPU: 2 cores minimum

### Check Internet
```bash
ping files.pythonhosted.org
```

### Use VPN
If PyPI is blocked in your region.

### Try Different Time
PyPI might be slow during peak hours.

---

## Database Password Fixed ✅

The password mismatch is now fixed:
- Database: `agroai_pass`
- Backend: `agroai_pass`

No more authentication errors!
