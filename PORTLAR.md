# AgroAI Pro - Port Konfiguratsiyasi

## 🌐 Servis Portlari

### Production Portlar

| Servis | Port | URL | Tavsif |
|--------|------|-----|--------|
| **Frontend** | 3002 | http://localhost:3002 | React web interfeys |
| **Backend API** | 8083 | http://localhost:8083 | FastAPI backend |
| **API Docs** | 8083 | http://localhost:8083/docs | Swagger dokumentatsiya |
| **PostgreSQL** | 5432 | localhost:5432 | Ma'lumotlar bazasi |

### Qo'shimcha Servislar (Ixtiyoriy)

| Servis | Port | URL | Tavsif |
|--------|------|-----|--------|
| **Airflow** | 8080 | http://localhost:8080 | Auto-training pipeline |
| **Telegram Bot** | - | - | Telegram orqali |

## 🚀 Ishga Tushirish

### Docker bilan (Tavsiya etiladi)

```bash
# Barcha servislarni ishga tushirish
docker compose up -d

# Statusni tekshirish
docker compose ps

# Loglarni ko'rish
docker compose logs -f
```

### Manual

#### Backend (Port 8083)
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8083 --reload
```

#### Frontend (Port 3002)
```bash
cd frontend
npm install
PORT=3002 npm start
```

## 🔧 Port O'zgartirish

### Backend Portini O'zgartirish

1. **docker-compose.yml**:
```yaml
backend:
  ports:
    - "YANGI_PORT:8000"  # Masalan: "9000:8000"
```

2. **.env**:
```env
REACT_APP_API_URL=http://localhost:YANGI_PORT
```

### Frontend Portini O'zgartirish

1. **docker-compose.yml**:
```yaml
frontend:
  ports:
    - "YANGI_PORT:3000"  # Masalan: "4000:3000"
```

2. **frontend/.env**:
```env
PORT=YANGI_PORT
```

## 🧪 Test Qilish

### Backend API Test
```bash
# Health check
curl http://localhost:8083/health

# API root
curl http://localhost:8083/

# Swagger UI
# Brauzerda: http://localhost:8083/docs
```

### Frontend Test
```bash
# Homepage
curl http://localhost:3002/

# Brauzerda: http://localhost:3002
```

## 🔥 Firewall Sozlamalari

Agar tashqi kirish kerak bo'lsa:

### Windows Firewall
```powershell
# Backend port ochish
New-NetFirewallRule -DisplayName "AgroAI Backend" -Direction Inbound -LocalPort 8083 -Protocol TCP -Action Allow

# Frontend port ochish
New-NetFirewallRule -DisplayName "AgroAI Frontend" -Direction Inbound -LocalPort 3002 -Protocol TCP -Action Allow
```

### Linux (ufw)
```bash
sudo ufw allow 8083/tcp
sudo ufw allow 3002/tcp
```

## 🌍 Production Deployment

### Nginx Reverse Proxy

```nginx
# Backend
server {
    listen 80;
    server_name api.yourdomain.com;
    
    location / {
        proxy_pass http://localhost:8083;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}

# Frontend
server {
    listen 80;
    server_name yourdomain.com;
    
    location / {
        proxy_pass http://localhost:3002;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 🐛 Muammolarni Hal Qilish

### Port band
```bash
# Windows
netstat -ano | findstr :8083
netstat -ano | findstr :3002

# Process ni to'xtatish
taskkill /PID <PID> /F
```

### Docker port conflict
```bash
# Barcha containerlarni to'xtatish
docker compose down

# Portlarni tekshirish
docker ps -a

# Qayta ishga tushirish
docker compose up -d
```

## 📝 Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://agroai_user:agroai_pass@postgres:5432/agroai
JWT_SECRET=your-secret-key
```

### Frontend (.env)
```env
PORT=3002
REACT_APP_API_URL=http://localhost:8083
```

## ✅ Tekshirish Ro'yxati

- [ ] Backend 8083 portda ishlayapti
- [ ] Frontend 3002 portda ishlayapti
- [ ] PostgreSQL 5432 portda ishlayapti
- [ ] Frontend backend ga ulanadi
- [ ] API documentation ochiladi
- [ ] Ro'yxatdan o'tish ishlaydi
- [ ] Login ishlaydi

## 🎯 Keyingi Qadamlar

1. ✅ Portlar sozlandi
2. ✅ Servislar ishga tushdi
3. ⏳ AI modellarni o'qitish
4. ⏳ Telegram bot sozlash
5. ⏳ Production deployment

---

**Savollar?** README.md va SETUP.md ni o'qing yoki GitHub Issues da savol bering.
