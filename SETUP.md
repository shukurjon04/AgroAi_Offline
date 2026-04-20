# AgroAI Pro - O'rnatish Qo'llanmasi

## Tezkor Ishga Tushirish

### 1. Docker bilan ishga tushirish (Tavsiya etiladi)

```bash
# .env faylini yaratish
copy .env.example .env

# Docker containerlarni ishga tushirish
docker-compose up -d

# Ma'lumotlar bazasini tekshirish
docker-compose logs postgres

# Backend API: http://localhost:8000/docs
# Frontend: http://localhost:3000
```

### 2. Manual o'rnatish

#### Backend
```bash
cd backend
pip install -r requirements.txt

# PostgreSQL o'rnatish va sozlash
# DATABASE_URL ni .env faylida sozlang

# Ishga tushirish
uvicorn main:app --reload
```

#### Frontend
```bash
cd frontend
npm install
npm start
```

#### Telegram Bot
```bash
cd telegram-bot
pip install -r requirements.txt

# .env faylida BOT_TOKEN ni sozlang
# @BotFather orqali bot yarating

python bot.py
```

## AI Modellarni Train Qilish

### Kasallik Aniqlash (CNN)
```python
# backend/ai_models/train_disease_model.py
# Dataset: PlantVillage yoki o'zingizning dataset
# Model: ResNet50, MobileNet, yoki custom CNN
```

### Hosil Prognozi (LSTM)
```python
# backend/ai_models/train_yield_model.py
# Dataset: tarixiy hosil ma'lumotlari, ob-havo
# Model: LSTM, Random Forest, XGBoost
```

## API Endpoints

### Authentication
- POST `/api/auth/register` - Ro'yxatdan o'tish
- POST `/api/auth/login` - Kirish

### Crops
- GET `/api/crops` - Barcha ekinlar
- POST `/api/crops` - Yangi ekin qo'shish

### Disease Detection
- POST `/api/disease/detect` - Kasallik aniqlash

### Forecast
- POST `/api/forecast/predict` - Hosil prognozi

### Decision
- POST `/api/decision/recommend` - Ekin tanlash tavsiyasi

### Analytics
- GET `/api/analytics/profit-risk/{user_id}` - Foyda/Risk analitikasi

## Telegram Bot Buyruqlari

- `/start` - Botni boshlash
- `/recommend` - Ekin tanlash tavsiyasi
- `/forecast` - Hosil prognozi
- `/help` - Yordam

## Keyingi Qadamlar

1. Haqiqiy AI modellarni train qilish
2. IoT sensorlar integratsiyasi
3. Mobil app (Flutter) yaratish
4. Kubernetes deployment
5. CI/CD pipeline sozlash
6. Monitoring va logging (Prometheus, Grafana)

## Muammolarni Hal Qilish

### Database connection error
```bash
# PostgreSQL ishga tushganini tekshiring
docker-compose ps
docker-compose logs postgres
```

### Frontend API connection error
```bash
# REACT_APP_API_URL to'g'ri sozlanganini tekshiring
# CORS sozlamalarini tekshiring
```

### Bot ishlamayapti
```bash
# BOT_TOKEN to'g'ri sozlanganini tekshiring
# API_URL backend bilan bog'lanishini tekshiring
```

## Qo'shimcha Resurslar

- FastAPI: https://fastapi.tiangolo.com
- React: https://react.dev
- TensorFlow: https://tensorflow.org
- python-telegram-bot: https://python-telegram-bot.org
