# AgroAI Pro - Aqlli Fermerlik Platformasi

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![React 18](https://img.shields.io/badge/react-18-blue.svg)](https://reactjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://www.docker.com/)

Fermerlar uchun AI-asoslangan qaror qabul qilish platformasi.

## Xususiyatlar
- 🌾 Kasallik aniqlash (CNN - ResNet50)
- 📊 Hosil prognozi (LSTM)
- 🎯 Ekin tanlash tavsiyasi (MCDM + Regression)
- 💰 Foyda va risk analitikasi
- 🤖 Telegram bot integratsiyasi
- 📱 Web va mobil interfeys
- 🔄 Auto-train pipeline (Airflow)

## Texnologiyalar
- Backend: FastAPI + PostgreSQL + TimescaleDB
- Frontend: React + Chart.js
- AI: TensorFlow, scikit-learn
- Training: Airflow, Cron
- Bot: python-telegram-bot
- Mobile: Flutter
- DevOps: Docker, Kubernetes

## Tezkor Ishga Tushirish

### 1. Platformani ishga tushirish
```bash
# .env faylini yaratish
copy .env.example .env

# Docker bilan ishga tushirish
docker-compose up -d

# Backend API: http://localhost:8000/docs
# Frontend: http://localhost:3000
```

### 2. AI Modellarni o'qitish
```bash
# Dataset yuklab olish
cd ai-training/disease_detection
python download_dataset.py

# Modellarni o'qitish
python train_cnn.py
cd ../yield_forecast
python train_lstm.py
cd ../crop_decision
python train_mcdm.py
```

### 3. Auto-train pipeline
```bash
# Airflow bilan
cd ai-training/auto_train_pipeline
docker-compose -f docker-compose.airflow.yml up -d

# Airflow UI: http://localhost:8080
```

## Qo'llanmalar
- [SETUP.md](SETUP.md) - O'rnatish qo'llanmasi
- [TRAINING_GUIDE.md](TRAINING_GUIDE.md) - AI training qo'llanmasi
- [ai-training/README.md](ai-training/README.md) - Dataset va modellar

## API Endpoints
- POST `/api/auth/register` - Ro'yxatdan o'tish
- POST `/api/auth/login` - Kirish
- POST `/api/disease/detect` - Kasallik aniqlash
- POST `/api/forecast/predict` - Hosil prognozi
- POST `/api/decision/recommend` - Ekin tanlash
- GET `/api/analytics/profit-risk/{user_id}` - Analitika

## Datasetlar
- PlantVillage: 54,000+ kasallik rasmlari
- Kaggle Plant Disease: qo'shimcha rasmlar
- OpenWeather API: ob-havo ma'lumotlari
- Custom: fermerlardan yig'ilgan ma'lumotlar

## Auto-Train Schedule
- Har kuni 02:00: Ob-havo ma'lumotlari yig'ish
- Har yakshanba 03:00: Modellarni qayta o'qitish

## Model Performance
- Disease Detection: ~92% accuracy
- Yield Forecast: ~0.45 RMSE
- Crop Decision: ~0.88 R²

## Production Deployment

### Kubernetes
```bash
# Apply configurations
kubectl apply -f kubernetes/deployment.yaml

# Check status
kubectl get pods
kubectl get services
```

### Manual Production Setup
```bash
# 1. Clone repository
git clone <repository-url>
cd agroai-pro

# 2. Setup environment
cp .env.example .env
# Edit .env with production values

# 3. Train models
cd ai-training
pip install -r requirements.txt
python disease_detection/train_real_cnn.py
python yield_forecast/train_real_lstm.py
python crop_decision/train_mcdm.py

# 4. Deploy with Docker
docker-compose up -d --build

# 5. Setup auto-train pipeline
cd auto_train_pipeline
docker-compose -f docker-compose.airflow.yml up -d
```

## Monitoring & Maintenance

### Check Services
```bash
# Docker services
docker-compose ps
docker-compose logs -f backend

# Database
docker exec -it <postgres-container> psql -U agroai_user -d agroai
```

### Model Updates
Models are automatically retrained weekly via Airflow. Manual retraining:
```bash
cd ai-training
python disease_detection/train_real_cnn.py
python yield_forecast/train_real_lstm.py
```

## Contributing
1. Fork repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## License
MIT License

## Support
- Email: support@agroai.uz
- Telegram: @agroai_support
- GitHub Issues: [Create Issue](https://github.com/your-repo/issues)
