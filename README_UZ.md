# AgroAI Pro - Aqlli Fermerlik Platformasi

[![Litsenziya: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![React 18](https://img.shields.io/badge/react-18-blue.svg)](https://reactjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)](https://fastapi.tiangolo.com/)

O'zbekiston fermerlari uchun sun'iy intellekt asosida qaror qabul qilish platformasi.

## 🌟 Asosiy Xususiyatlar

### 1. 🔬 Kasallik Aniqlash
- **CNN Model**: EfficientNetB0 (Transfer Learning)
- **Aniqlik**: 92-95%
- **38 ta** kasallik kategoriyasi
- Real vaqtda aniqlash va davolash tavsiyalari

### 2. 📊 Hosil Prognozi
- **LSTM Model**: Bidirectional LSTM
- **Aniqlik**: RMSE ~0.4-0.6
- 30 kunlik ob-havo ma'lumotlari asosida
- Foyda va xarajat hisoblash

### 3. 🎯 Ekin Tanlash
- **MCDM Algoritmi**: Multi-Criteria Decision Making
- Tuproq, ob-havo, byudjet asosida
- Maksimal foyda yoki minimal risk

### 4. 💰 Analitika
- Real vaqt statistikasi
- Interaktiv grafiklar
- Foyda/Risk tahlili
- Tarixiy ma'lumotlar

### 5. 🤖 Telegram Bot
- Ekin tavsiyalari
- Hosil prognozi
- Kasallik aniqlash
- Oson foydalanish

## 🚀 Tezkor Boshlash

### 1. O'rnatish

```bash
# Loyihani yuklab oling
git clone <repository-url>
cd agroai-pro

# Environment faylini yarating
copy .env.example .env

# Docker bilan ishga tushiring
docker-compose up -d
```

### 2. Platformaga Kirish

- **Backend API**: http://localhost:8000/docs
- **Frontend**: http://localhost:3000
- **Airflow**: http://localhost:8080

### 3. AI Modellarni O'qitish

```bash
# Windows
scripts\train_all_models.bat

# Linux/Mac
bash scripts/train_all_models.sh
```

## 📋 Tizim Talablari

### Minimal Talablar
- **Python**: 3.11 yoki yuqori
- **Node.js**: 18 yoki yuqori
- **Docker**: 24 yoki yuqori
- **RAM**: 4GB minimum (8GB tavsiya etiladi)
- **Disk**: 50GB bo'sh joy

### AI Training uchun
- **RAM**: 8GB minimum (CPU), 4GB (GPU)
- **GPU**: NVIDIA (ixtiyoriy, tezlashtiradi)
- **Disk**: 20GB dataset uchun

⚠️ **Xotira Muammolari**: Agar training paytida xotira yetmasa, `TRAINING_GUIDE.md` da optimizatsiya yo'riqnomasini ko'ring.

## 🏗️ Arxitektura

### Backend
- **Framework**: FastAPI
- **Ma'lumotlar bazasi**: PostgreSQL + TimescaleDB
- **Autentifikatsiya**: JWT
- **AI/ML**: TensorFlow, scikit-learn

### Frontend
- **Framework**: React 18
- **Routing**: React Router v6
- **Grafiklar**: Chart.js
- **HTTP**: Axios

### DevOps
- **Docker**: Konteynerizatsiya
- **Kubernetes**: Orkestrlash
- **GitHub Actions**: CI/CD
- **Airflow**: Auto-training

## 📚 Hujjatlar

- [QUICKSTART.md](QUICKSTART.md) - Tezkor boshlash
- [SETUP.md](SETUP.md) - To'liq o'rnatish
- [TRAINING_GUIDE.md](TRAINING_GUIDE.md) - AI o'qitish
- [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md) - Integratsiya
- [DEPLOYMENT.md](DEPLOYMENT.md) - Production deployment
- [CONTRIBUTING.md](CONTRIBUTING.md) - Hissa qo'shish

## 🎯 Foydalanish

### 1. Ro'yxatdan O'tish
```
Frontend: http://localhost:3000
1. "Ro'yxatdan o'tish" tugmasini bosing
2. Ma'lumotlarni kiriting
3. Kirish
```

### 2. Kasallik Aniqlash
```
1. "Kasallik Aniqlash" bo'limiga o'ting
2. O'simlik rasmini yuklang
3. "Aniqlash" tugmasini bosing
4. Natija va davolash tavsiyalarini ko'ring
```

### 3. Hosil Prognozi
```
1. "Hosil Prognozi" bo'limiga o'ting
2. Ekin turini tanlang
3. Yer maydoni va tuproq turini kiriting
4. Joylashuvni kiriting
5. "Prognoz Olish" tugmasini bosing
```

### 4. Ekin Tanlash
```
1. "Ekin Tanlash" bo'limiga o'ting
2. Yer maydoni va byudjetni kiriting
3. Maqsadni tanlang (foyda yoki risk)
4. "Tavsiya Olish" tugmasini bosing
```

## 🤖 Telegram Bot

### Bot Yaratish
```bash
1. @BotFather ga yozing
2. /newbot buyrug'ini yuboring
3. Bot nomini kiriting
4. Token oling
5. .env faylida BOT_TOKEN ni o'rnating
```

### Bot Ishga Tushirish
```bash
cd telegram-bot
pip install -r requirements.txt
python bot.py
```

### Bot Buyruqlari
- `/start` - Botni boshlash
- `/recommend` - Ekin tanlash
- `/forecast` - Hosil prognozi
- `/help` - Yordam

## 📊 Model Ko'rsatkichlari

### Kasallik Aniqlash
- **Aniqlik**: 92-95%
- **Precision**: ~91%
- **Recall**: ~93%
- **F1 Score**: ~92%

### Hosil Prognozi
- **RMSE**: 0.4-0.6
- **MAE**: 0.3-0.5
- **R²**: 0.85-0.90

### Ekin Tanlash
- **R²**: ~0.88
- **Aniqlik**: ~85%

## 🔧 Muammolarni Hal Qilish

### Backend ishlamayapti
```bash
# Loglarni ko'ring
docker-compose logs backend

# Ma'lumotlar bazasini tekshiring
docker-compose ps postgres

# Qayta ishga tushiring
docker-compose restart backend
```

### Frontend yuklanmayapti
```bash
# API URL ni tekshiring
echo %REACT_APP_API_URL%

# Qayta build qiling
docker-compose up -d --build frontend
```

### Modellar yuklanmayapti
```bash
# Modellar mavjudligini tekshiring
dir backend\ai_models\trained

# Qayta o'qiting
cd ai-training
python disease_detection\train_real_cnn.py
```

## 🌐 Production Deployment

### Docker Compose
```bash
# Production rejimda ishga tushirish
docker-compose -f docker-compose.prod.yml up -d
```

### Kubernetes
```bash
# Secrets yaratish
kubectl apply -f kubernetes/secrets.yaml

# Deploy qilish
kubectl apply -f kubernetes/deployment.yaml

# Statusni tekshirish
kubectl get pods
kubectl get services
```

## 🔐 Xavfsizlik

- JWT autentifikatsiya
- Parol shifrlash (bcrypt)
- CORS sozlamalari
- SQL injection himoyasi
- XSS himoyasi
- HTTPS/SSL qo'llab-quvvatlash

## 🤝 Hissa Qo'shish

Loyihaga hissa qo'shishni xohlaymiz! [CONTRIBUTING.md](CONTRIBUTING.md) ni o'qing.

### Hissa Qo'shish Yo'llari
- Model yaxshilash
- Yangi xususiyatlar
- Bug fix
- Hujjatlar
- Test yozish
- UI/UX yaxshilash

## 📞 Qo'llab-quvvatlash

- **Email**: support@agroai.uz
- **Telegram**: @agroai_support
- **GitHub**: [Issues](https://github.com/your-repo/issues)

## 📄 Litsenziya

MIT License - [LICENSE](LICENSE) faylini ko'ring

## 🙏 Minnatdorchilik

- PlantVillage Dataset
- Kaggle Community
- OpenWeather API
- TensorFlow jamoasi
- FastAPI jamoasi
- React jamoasi
- O'zbekiston fermerlari

## 🎓 O'rganish Resurslari

- [FastAPI Hujjatlari](https://fastapi.tiangolo.com)
- [React Hujjatlari](https://react.dev)
- [TensorFlow Darsliklar](https://tensorflow.org/tutorials)
- [Docker Hujjatlari](https://docs.docker.com)
- [Kubernetes Hujjatlari](https://kubernetes.io/docs)

## 📈 Yo'l Xaritasi

### Faza 1 (Bajarildi) ✅
- Asosiy ML modellar
- Web platforma
- API ishlab chiqish
- Asosiy deployment

### Faza 2 (Jarayonda) 🔄
- Model optimizatsiyasi
- Qo'shimcha ekin turlari
- UI/UX yaxshilash
- Performance tuning

### Faza 3 (Rejalashtirilgan) 📋
- Mobil ilova (Flutter)
- IoT integratsiya
- Real vaqt monitoring
- Ko'p tillilik
- Bozor integratsiyasi

### Faza 4 (Kelajak) 🔮
- AR o'simlik skanerlash
- Blockchain integratsiya
- Ovozli buyruqlar
- Offline rejim
- Kengaytirilgan analitika

## 🌟 Loyiha Statistikasi

- **Kod Qatorlari**: 15,000+
- **Fayllar**: 100+
- **Komponentlar**: 30+
- **API Endpointlar**: 15+
- **ML Modellar**: 3
- **Qo'llab-quvvatlanadigan Ekinlar**: 20+
- **Kasallik Kategoriyalari**: 38

## 🎉 Muvaffaqiyat Ko'rsatkichlari

- Kasallik Aniqlash: 92%+ aniqlik
- Hosil Prognozi: <0.5 RMSE
- Foydalanuvchi Qoniqishi: 4.5+ yulduz
- Javob Vaqti: <2s

---

**O'zbekiston fermerlari uchun ❤️ bilan yaratildi** 🇺🇿🌾
