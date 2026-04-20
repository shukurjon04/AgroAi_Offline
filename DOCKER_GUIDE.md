# 🐳 Docker bilan Ishga Tushirish

## 📋 Talablar

- Docker Desktop o'rnatilgan bo'lishi kerak
- Windows: https://www.docker.com/products/docker-desktop/

## 🚀 Tezkor Boshlash

### 1. Docker Desktop ni Ishga Tushiring

Docker Desktop dasturini oching va ishga tushishini kuting.

### 2. Barcha Servislarni Ishga Tushiring

**Windows:**
```cmd
docker-start.bat
```

**Linux/Mac:**
```bash
chmod +x docker-start.sh
./docker-start.sh
```

Yoki qo'lda:
```bash
docker-compose up -d --build
```

### 3. Servislar Tekshirish

**Backend API:**
- URL: http://localhost:8003/docs
- Health: http://localhost:8003/health

**Frontend:**
- URL: http://localhost:3002

**PostgreSQL:**
- Host: localhost
- Port: 5432
- Database: agroai
- User: agroai_user
- Password: agroai_pass

## 📊 Servislar

| Service | Port | URL |
|---------|------|-----|
| Backend | 8003 | http://localhost:8003 |
| Frontend | 3002 | http://localhost:3002 |
| PostgreSQL | 5432 | localhost:5432 |

## 🔧 Docker Buyruqlar

### Servislarni Ko'rish
```bash
docker-compose ps
```

### Loglarni Ko'rish
```bash
# Barcha servislar
docker-compose logs -f

# Faqat backend
docker-compose logs -f backend

# Faqat frontend
docker-compose logs -f frontend
```

### Servislarni To'xtatish
```bash
docker-compose down
```

### Servislarni Qayta Ishga Tushirish
```bash
docker-compose restart
```

### Bitta Servisni Qayta Ishga Tushirish
```bash
docker-compose restart backend
docker-compose restart frontend
```

### Containerga Kirish
```bash
# Backend
docker-compose exec backend bash

# Frontend
docker-compose exec frontend sh

# PostgreSQL
docker-compose exec postgres psql -U agroai_user -d agroai
```

### Images ni Qayta Build Qilish
```bash
docker-compose build --no-cache
docker-compose up -d
```

## 🐛 Troubleshooting

### 1. Port Band

Agar port band bo'lsa:
```bash
# Portni tekshirish
netstat -ano | findstr :8003
netstat -ano | findstr :3002

# Eski containerlarni to'xtatish
docker-compose down
```

### 2. Database Connection Error

```bash
# PostgreSQL holatini tekshirish
docker-compose ps postgres

# PostgreSQL loglarini ko'rish
docker-compose logs postgres

# Database ni qayta yaratish
docker-compose down -v
docker-compose up -d
```

### 3. Backend Ishlamayapti

```bash
# Backend loglarini ko'rish
docker-compose logs backend

# Backend ni qayta build qilish
docker-compose build backend
docker-compose up -d backend
```

### 4. Frontend Ishlamayapti

```bash
# Frontend loglarini ko'rish
docker-compose logs frontend

# Frontend ni qayta build qilish
docker-compose build frontend
docker-compose up -d frontend
```

### 5. Barcha Containerlarni Tozalash

```bash
# Barcha containerlar va volumelarni o'chirish
docker-compose down -v

# Barcha images ni o'chirish
docker system prune -a

# Qayta build va ishga tushirish
docker-compose up -d --build
```

## 📝 Konfiguratsiya

### Backend Environment Variables

`docker-compose.yml` da:
```yaml
environment:
  DATABASE_URL: postgresql://agroai_user:agroai_pass@postgres:5432/agroai
  JWT_SECRET: your-secret-key-change-in-production
```

### Frontend Environment Variables

`frontend/.env`:
```
REACT_APP_API_URL=http://localhost:8003
PORT=3000
```

## 🔄 Development Workflow

### 1. Kod O'zgartirish

Backend va frontend kodlari volume orqali mount qilingan, shuning uchun:
- Backend: Auto-reload ishlaydi
- Frontend: Hot reload ishlaydi

### 2. Dependencies Qo'shish

**Backend:**
```bash
# requirements.txt ga qo'shing
docker-compose build backend
docker-compose up -d backend
```

**Frontend:**
```bash
# package.json ga qo'shing
docker-compose build frontend
docker-compose up -d frontend
```

### 3. Database Migration

```bash
# Backend containerga kirish
docker-compose exec backend bash

# Migration yaratish
alembic revision --autogenerate -m "description"

# Migration qo'llash
alembic upgrade head
```

## 📊 Monitoring

### Container Stats
```bash
docker stats
```

### Disk Usage
```bash
docker system df
```

### Container Logs Size
```bash
docker-compose logs --tail=100 backend
```

## 🎯 Production Deployment

### 1. Environment Variables

Production uchun `.env` fayl yarating:
```bash
DATABASE_URL=postgresql://user:pass@host:5432/db
JWT_SECRET=strong-secret-key
REACT_APP_API_URL=https://api.yourdomain.com
```

### 2. Docker Compose Override

`docker-compose.prod.yml` yarating:
```yaml
version: '3.8'
services:
  backend:
    restart: always
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - JWT_SECRET=${JWT_SECRET}
  
  frontend:
    restart: always
    environment:
      - REACT_APP_API_URL=${REACT_APP_API_URL}
```

### 3. Deploy

```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

## ✅ Tekshirish Ro'yxati

- [ ] Docker Desktop ishga tushgan
- [ ] `docker-compose up -d --build` bajarildi
- [ ] Backend: http://localhost:8003/docs ochiladi
- [ ] Frontend: http://localhost:3002 ochiladi
- [ ] PostgreSQL: `docker-compose ps postgres` - healthy
- [ ] Ro'yxatdan o'tish ishlaydi
- [ ] Kirish ishlaydi
- [ ] Dashboard ochiladi

## 🎉 Xulosa

Docker bilan barcha servislar:
- ✅ Backend: Port 8003
- ✅ Frontend: Port 3002
- ✅ PostgreSQL: Port 5432
- ✅ Auto-reload ishlaydi
- ✅ Volume persistence

**Ishga tushirish:** `docker-start.bat` yoki `docker-compose up -d`

---

**Muallif**: AgroAI Pro Team  
**Sana**: 2026-02-20
