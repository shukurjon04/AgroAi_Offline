# AgroAI Pro - Tezkor Boshlash

## Windows

### 1. Tizim Talablari
- Python 3.11+
- Docker Desktop
- 8GB+ RAM
- 20GB+ disk space

### 2. O'rnatish

```cmd
# Loyihani yuklab oling
git clone <repository-url>
cd agroai-pro

# Tezkor ishga tushirish
scripts\quick_start.bat
```

Bu script:
- Python va Docker ni tekshiradi
- Kerakli papkalarni yaratadi
- Python kutubxonalarini o'rnatadi
- Docker servislarni ishga tushiradi

### 3. AI Modellarni O'qitish

```cmd
# Kaggle API sozlash (birinchi marta)
scripts\setup_kaggle.bat

# Barcha modellarni o'qitish
scripts\train_all_models.bat
```

### 4. Platformadan Foydalanish

- Backend API: http://localhost:8000/docs
- Frontend: http://localhost:3000
- Airflow: http://localhost:8080 (username: admin, password: admin)

## Linux/Mac

### 1. O'rnatish

```bash
# Python va Docker o'rnatilganini tekshiring
python3 --version
docker --version

# Dependencies
cd ai-training
pip3 install -r requirements.txt
cd ..

# Docker servislar
docker-compose up -d
```

### 2. AI Modellarni O'qitish

```bash
# Kaggle API
bash scripts/setup_kaggle.sh

# Modellar
bash scripts/train_all_models.sh
```

## Muammolarni Hal Qilish

### Python topilmadi
```cmd
# Python o'rnating
https://www.python.org/downloads/

# PATH ga qo'shing
```

### Docker ishlamayapti
```cmd
# Docker Desktop o'rnating
https://www.docker.com/products/docker-desktop

# Ishga tushiring va qayta urinib ko'ring
```

### Port band
```cmd
# Portlarni tekshiring
netstat -ano | findstr :8000
netstat -ano | findstr :3000

# Yoki docker-compose.yml da portlarni o'zgartiring
```

### Xotira yetmayapti
```cmd
# Docker Desktop Settings
# Resources → Memory → 8GB ga oshiring
```

## Keyingi Qadamlar

1. ✅ Platformani ishga tushirish
2. ✅ Frontend da ro'yxatdan o'tish
3. ⏳ Dataset yuklab olish
4. ⏳ Modellarni o'qitish
5. ⏳ Auto-train pipeline sozlash

## Yordam

- SETUP.md - To'liq o'rnatish qo'llanmasi
- TRAINING_GUIDE.md - AI training qo'llanmasi
- ai-training/README.md - Dataset va modellar
