# AgroAI Pro - AI Training Pipeline

AI modellarni o'qitish va auto-train pipeline.

## Struktura

```
ai-training/
├── disease_detection/      # CNN kasallik aniqlash
├── yield_forecast/         # LSTM hosil prognozi
├── crop_decision/          # MCDM ekin tanlash
├── auto_train_pipeline/    # Airflow/Cron auto-train
└── monitoring/             # Metrics tracking
```

## 1. Dataset Tayyorlash

### Kasallik Aniqlash Dataset
```bash
cd disease_detection

# Kaggle API key sozlash
mkdir -p ~/.kaggle
# kaggle.json faylini ~/.kaggle/ ga joylashtiring

# Dataset yuklab olish
python download_dataset.py
```

**Datasetlar:**
- PlantVillage: 54,000+ rasmlar, 38 kasallik kategoriyasi
- Kaggle Plant Disease: qo'shimcha rasmlar
- Custom: mobil app orqali fermerlardan yig'ilgan rasmlar

### Ob-havo Ma'lumotlari
```bash
cd yield_forecast

# OpenWeather API key sozlash
export OPENWEATHER_API_KEY="your_api_key"

# Ma'lumotlar yig'ish
python collect_weather_data.py
```

## 2. Modellarni O'qitish

### Disease Detection (CNN)
```bash
cd disease_detection
python train_cnn.py
```

**Model:**
- Architecture: ResNet50 (Transfer Learning)
- Input: 224x224 RGB images
- Output: 38 kasallik kategoriyasi
- Augmentation: rotation, flip, brightness, zoom
- Accuracy: ~92%

### Yield Forecast (LSTM)
```bash
cd yield_forecast
python train_lstm.py
```

**Model:**
- Architecture: LSTM (3 layers)
- Input: 30 kunlik time series (temperature, humidity, rainfall, soil_ph)
- Output: hosil prognozi (tonna)
- RMSE: ~0.45

### Crop Decision (MCDM + Regression)
```bash
cd crop_decision
python train_mcdm.py
```

**Models:**
- Yield: GradientBoostingRegressor
- Profit: GradientBoostingRegressor
- Risk: RandomForestRegressor
- R²: ~0.88

## 3. Auto-Train Pipeline

### Airflow bilan (Tavsiya etiladi)
```bash
cd auto_train_pipeline

# Airflow ishga tushirish
docker-compose -f docker-compose.airflow.yml up -d

# Airflow UI: http://localhost:8080
# Username: admin, Password: admin
```

**Schedule:**
- Har yakshanba soat 03:00 da modellar qayta o'qitiladi
- Har kuni soat 02:00 da ob-havo ma'lumotlari yig'iladi

### Cron bilan (Oddiy variant)
```bash
cd auto_train_pipeline
python cron_train.py
```

## 4. Monitoring

```bash
cd monitoring
python track_metrics.py
```

**Kuzatiladigan metrikalar:**
- Disease Detection: accuracy, precision, recall, F1
- Yield Forecast: MAE, RMSE, R²
- Crop Decision: R², prediction error

## 5. Model Deployment

O'qitilgan modellar avtomatik ravishda backend ga deploy qilinadi:

```
backend/ai_models/trained/
├── disease_detection_best.h5
├── yield_forecast_best.h5
├── crop_yield_model.pkl
├── crop_profit_model.pkl
└── crop_risk_model.pkl
```

## Pipeline Workflow

```
1. Data Collection
   ├── Weather API (daily)
   ├── Farmer submissions
   └── Market prices

2. Model Training (weekly)
   ├── Disease Detection CNN
   ├── Yield Forecast LSTM
   └── Crop Decision MCDM

3. Model Evaluation
   ├── Compare with previous version
   └── Save metrics

4. Deployment
   ├── Copy to backend
   └── Restart API service

5. Notification
   ├── Telegram bot
   └── Email report
```

## Requirements

```bash
pip install -r auto_train_pipeline/requirements.txt
```

## Kaggle API Setup

1. Kaggle.com ga kiring
2. Account → API → Create New API Token
3. kaggle.json yuklab oling
4. `~/.kaggle/kaggle.json` ga joylashtiring
5. `chmod 600 ~/.kaggle/kaggle.json`

## OpenWeather API Setup

1. https://openweathermap.org/api ga kiring
2. Free API key oling
3. `.env` faylida sozlang:
```
OPENWEATHER_API_KEY=your_api_key
```

## Troubleshooting

### ⚠️ Xotira Muammolari (Memory Issues)
**Agar "could not create a memory object" xatosi chiqsa:**

📖 **[MEMORY_OPTIMIZATION.md](MEMORY_OPTIMIZATION.md)** - To'liq yo'riqnoma

**Tezkor yechim:**
- Barcha scriptlar xotira tejovchi versiyaga yangilandi
- Batch size: 32 → 8 (Disease), 32 → 16 (Yield)
- Image size: 224 → 128
- Model: ResNet50 → MobileNetV2 (yengilroq)
- RAM talab: 8GB → 4GB

### Dataset yuklanmayapti
- Kaggle API key to'g'ri sozlanganini tekshiring
- Internet aloqasini tekshiring

### Airflow ishlamayapti
- PostgreSQL ishga tushganini tekshiring
- Airflow DB ni initialize qiling: `airflow db init`

## Next Steps

1. Haqiqiy datasetlar bilan o'qitish
2. Hyperparameter tuning
3. Model ensemble
4. A/B testing
5. Production monitoring
