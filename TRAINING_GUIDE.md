# AgroAI Pro - AI Training Qo'llanmasi

## Tezkor Boshlash

### 1. Dataset Tayyorlash

#### Kaggle API Setup
```bash
# Kaggle account yarating: https://kaggle.com
# API token oling: https://www.kaggle.com/settings → API → Create New Token

# Windows
mkdir %USERPROFILE%\.kaggle
copy kaggle.json %USERPROFILE%\.kaggle\

# Linux/Mac
mkdir -p ~/.kaggle
cp kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json
```

#### Dataset Yuklab Olish
```bash
cd ai-training/disease_detection
python download_dataset.py
```

**Datasetlar:**
- PlantVillage: 54,000+ rasmlar
- Kaggle Plant Disease: qo'shimcha rasmlar
- Custom: mobil app orqali yig'ilgan

### 2. Modellarni O'qitish

#### Disease Detection (CNN)
```bash
cd ai-training/disease_detection
python train_cnn.py
```

**Kutilayotgan natija:**
- Training time: 2-4 soat (GPU bilan)
- Accuracy: ~90-95%
- Model size: ~100MB

#### Yield Forecast (LSTM)
```bash
cd ai-training/yield_forecast

# Avval ob-havo ma'lumotlarini yig'ing
export OPENWEATHER_API_KEY="your_key"
python collect_weather_data.py

# Keyin modelni o'qiting
python train_lstm.py
```

**Kutilayotgan natija:**
- Training time: 30-60 daqiqa
- RMSE: ~0.4-0.6
- Model size: ~50MB

#### Crop Decision (MCDM)
```bash
cd ai-training/crop_decision
python train_mcdm.py
```

**Kutilayotgan natija:**
- Training time: 10-20 daqiqa
- R²: ~0.85-0.90
- Model size: ~10MB

### 3. Auto-Train Pipeline

#### Variant 1: Airflow (Tavsiya etiladi)
```bash
cd ai-training/auto_train_pipeline

# Airflow ishga tushirish
docker-compose -f docker-compose.airflow.yml up -d

# Airflow UI: http://localhost:8080
# Username: admin
# Password: admin

# DAG ni activate qiling
# Schedule: Har yakshanba soat 03:00
```

#### Variant 2: Cron (Oddiy)
```bash
cd ai-training/auto_train_pipeline
python cron_train.py
```

**Schedule:**
- Har kuni 02:00: Ob-havo ma'lumotlari yig'ish
- Har yakshanba 03:00: Modellarni qayta o'qitish

### 4. Monitoring

```bash
cd ai-training/monitoring
python track_metrics.py
```

**Kuzatiladigan metrikalar:**
- Training accuracy/loss
- Validation metrics
- Model comparison
- Training history

## Production Deployment

### Modellarni Backend ga Ko'chirish

```bash
# Train qilingan modellar
ai-training/
├── models/
│   ├── disease_detection_best.h5
│   ├── yield_forecast_best.h5
│   ├── crop_yield_model.pkl
│   ├── crop_profit_model.pkl
│   └── crop_risk_model.pkl

# Backend ga ko'chirish
backend/ai_models/trained/
```

### API Integration

Backend avtomatik ravishda yangi modellarni ishlatadi:
- `disease_detector_production.py`
- `yield_predictor_production.py`
- `crop_recommender.py`

## Dataset Manbalar

### 1. PlantVillage Dataset
- URL: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
- Size: ~2GB
- Classes: 38 kasallik kategoriyasi
- Images: 54,000+

### 2. New Plant Diseases Dataset
- URL: https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset
- Size: ~3GB
- Classes: 38 kategoriya
- Images: 87,000+

### 3. OpenWeather API
- URL: https://openweathermap.org/api
- Free tier: 1,000 calls/day
- Historical data: Premium

### 4. Custom Dataset
Mobil app orqali fermerlardan:
- Kasallik rasmlari
- Hosil ma'lumotlari
- Tuproq ma'lumotlari

## Model Architecture

### Disease Detection CNN (Xotira Tejovchi)
```
MobileNetV2 (Transfer Learning) - ResNet50 dan yengilroq
├── Input: 128x128x3 (224x224 o'rniga)
├── Base: MobileNetV2 (ImageNet weights, frozen)
├── GlobalAveragePooling2D
├── Dense(256, relu)
├── Dropout(0.4)
└── Dense(38, softmax)

Batch Size: 8 (CPU), 16 (GPU)
```

### Yield Forecast LSTM (Xotira Tejovchi)
```
LSTM Model
├── Input: (30, 4) - 30 days, 4 features
├── LSTM(64, return_sequences=True)
├── Dropout(0.3)
├── LSTM(32)
├── Dropout(0.2)
├── Dense(16, relu)
└── Dense(1)

Batch Size: 16
```

### Crop Decision Ensemble (Xotira Tejovchi)
```
3 Models:
├── Yield: GradientBoostingRegressor (n_estimators=100)
├── Profit: GradientBoostingRegressor (n_estimators=100)
└── Risk: RandomForestRegressor (n_estimators=100)
```

## Troubleshooting

### GPU ishlatish
```python
# TensorFlow GPU
import tensorflow as tf
print(tf.config.list_physical_devices('GPU'))

# CUDA va cuDNN o'rnatilgan bo'lishi kerak
```

### ⚠️ Xotira Muammolari (Memory Issues)

#### Agar "could not create a memory object" xatosi chiqsa:

**1. Batch Size ni Kamaytiring**
```python
# train_cnn.py da
BATCH_SIZE = 8  # 32 o'rniga (CPU uchun)
BATCH_SIZE = 16  # GPU uchun
```

**2. Image Size ni Kamaytiring**
```python
# train_cnn.py da
IMG_SIZE = 128  # 224 o'rniga
```

**3. Yengilroq Model Ishlating**
```python
# ResNet50 o'rniga MobileNetV2
from tensorflow.keras.applications import MobileNetV2
base_model = MobileNetV2(weights='imagenet', include_top=False)
```

**4. CPU Thread larni Cheklang**
```python
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
tf.config.threading.set_intra_op_parallelism_threads(2)
tf.config.threading.set_inter_op_parallelism_threads(2)
```

**5. Swap Memory ni Oshiring (Windows)**
```
Control Panel → System → Advanced → Performance Settings → 
Advanced → Virtual Memory → Change
Recommended: 2x RAM size
```

#### Xotira Talablari:
- Disease Detection: 4-8GB RAM (CPU), 2-4GB (GPU)
- Yield Forecast: 2-4GB RAM
- Crop Decision: 1-2GB RAM

### Dataset yuklanmayapti
```bash
# Kaggle API key tekshirish
kaggle datasets list

# Internet aloqasini tekshirish
ping kaggle.com
```

## Performance Optimization

### Data Augmentation
- Rotation: ±40°
- Flip: horizontal, vertical
- Brightness: 0.8-1.2
- Zoom: ±20%

### Hyperparameter Tuning
```python
# Learning rate
lr = [0.001, 0.0001, 0.00001]

# Batch size
batch_size = [16, 32, 64]

# Epochs
epochs = [50, 100, 150]
```

### Model Ensemble
```python
# 3 ta modelni birlashtirish
predictions = (model1.predict(X) + 
               model2.predict(X) + 
               model3.predict(X)) / 3
```

## Next Steps

1. ✅ Dataset yuklab olish
2. ✅ Modellarni o'qitish
3. ✅ Auto-train pipeline sozlash
4. ⏳ Hyperparameter tuning
5. ⏳ Model ensemble
6. ⏳ A/B testing
7. ⏳ Production monitoring

## Resources

- TensorFlow: https://tensorflow.org
- Keras: https://keras.io
- Scikit-learn: https://scikit-learn.org
- Airflow: https://airflow.apache.org
- Kaggle: https://kaggle.com
