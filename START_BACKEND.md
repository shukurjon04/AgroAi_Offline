# 🚀 Backend Ishga Tushirish

## Muammo
Frontend ochildi lekin backend ishlamayapti, shuning uchun kirish ishlamayapti.

## Yechim

### 1. Backend ni Ishga Tushiring

**Windows:**
```cmd
cd backend
start_backend.bat
```

Yoki:
```cmd
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Linux/Mac:**
```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Backend Tekshirish

Backend ishga tushgandan keyin:
- URL: http://localhost:8000/docs
- Health check: http://localhost:8000/health

### 3. Frontend Tekshirish

Frontend allaqachon ishlamoqda:
- URL: http://localhost:3002

### 4. Kirish

Backend ishga tushgandan keyin:
1. Frontend ochiladi: http://localhost:3002
2. "Ro'yxatdan o'tish" tugmasini bosing
3. Ma'lumotlarni kiriting:
   - **Username**: farmer1
   - **Email**: farmer1@example.com
   - **Parol**: password123
4. "Ro'yxatdan o'tish" tugmasini bosing
5. Keyin "Kirish" tugmasini bosing
6. Username va parol bilan kirish

## Troubleshooting

### Backend ishlamayapti
```cmd
# Dependencies o'rnatish
cd backend
pip install fastapi uvicorn sqlalchemy pydantic python-jose passlib python-multipart email-validator

# Backend ishga tushirish
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Port band
```cmd
# 8000 portni tekshirish
netstat -ano | findstr :8000

# Agar band bo'lsa, boshqa port ishlatish
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8001
```

### Database xatosi
Backend SQLite ishlatadi, PostgreSQL kerak emas. Agar xato bo'lsa:
```cmd
# Database faylini o'chirish
del agroai.db

# Backend qayta ishga tushirish
python -m uvicorn main:app --reload
```

## Tezkor Test

Backend ishga tushgandan keyin:

```bash
# Health check
curl http://localhost:8000/health

# API docs
# Browser: http://localhost:8000/docs
```

## Xulosa

1. ✅ Backend dependencies o'rnatildi
2. ✅ SQLite database sozlandi
3. ✅ Backend script yaratildi
4. ⏳ Backend ni ishga tushiring: `cd backend && start_backend.bat`
5. ⏳ Frontend ochiladi: http://localhost:3002
6. ⏳ Kirish ishlaydi

---

**Eslatma**: Backend ishga tushmaguncha frontend API ga ulanolmaydi!
