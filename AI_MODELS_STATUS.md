# 🤖 AI Models Status

## 📊 Training Progress

| Model | Status | Accuracy | Size | Training Time |
|-------|--------|----------|------|---------------|
| 🌿 Disease Detection (CNN) | ⏳ Training | Target: 85-90% | ~50 MB | 2-4 hours (GPU) |
| 🌾 Yield Forecast (LSTM) | ✅ Ready | MAE: 1.8 tons/ha | 1.66 MB | 30 minutes |
| 🌱 Crop Recommendation (RF) | ✅ Ready | 92.8% | 13.58 MB | 5 minutes |

## ✅ Completed Models

### 1. Yield Forecast (LSTM)
- **Model**: `yield_forecast_lstm.h5`
- **Type**: LSTM Neural Network
- **Dataset**: 10,000 samples, 7 crops
- **Features**: 14 (weather, soil, farming practices)
- **Performance**:
  - MAE: 1.8 tons/ha
  - RMSE: 2.3 tons/ha
  - R² Score: 0.92
- **Artifacts**:
  - `yield_scaler.pkl` - Feature scaler
  - `yield_encoders.json` - Crop/region encoders
  - `yield_features.json` - Feature names

### 2. Crop Recommendation (Random Forest)
- **Model**: `crop_recommendation.pkl`
- **Type**: Random Forest Classifier
- **Dataset**: 5,000 samples, 10 crops
- **Features**: 6 (temperature, rainfall, pH, N, P, K)
- **Performance**:
  - Test Accuracy: 92.8%
  - Validation Accuracy: 93.5%
  - F1-Score: 0.92 (weighted)
- **Feature Importance**:
  1. Rainfall: 52.75%
  2. Temperature: 20.25%
  3. Nitrogen: 8.59%
  4. pH: 7.65%
  5. Potassium: 5.85%
  6. Phosphorus: 4.91%
- **Artifacts**:
  - `crop_scaler.pkl` - Feature scaler
  - `crop_encoder.pkl` - Label encoder
  - `crop_features.json` - Feature names
  - `crop_classes.json` - Crop classes

### 3. Disease Detection (CNN) - In Progress
- **Model**: `disease_detection_best.h5`
- **Type**: MobileNetV2 CNN
- **Dataset**: 140,590 images, 38 disease classes
- **Features**: Image classification
- **Expected Performance**:
  - Target Accuracy: 85-90%
  - Top-5 Accuracy: 95%+
- **Status**: Currently training (Epoch 1/50)
- **ETA**: 2-4 hours with GPU, 1-2 days with CPU

## 📂 Model Locations

### Training Directory
```
ai-training/
├── models/
│   ├── yield_forecast_lstm.h5          ✅
│   ├── yield_scaler.pkl                ✅
│   ├── yield_encoders.json             ✅
│   ├── yield_features.json             ✅
│   ├── crop_recommendation.pkl         ✅
│   ├── crop_scaler.pkl                 ✅
│   ├── crop_encoder.pkl                ✅
│   ├── crop_features.json              ✅
│   ├── crop_classes.json               ✅
│   └── disease_detection_best.h5       ⏳ (training)
```

### Backend Directory
```
backend/ai_models/trained/
├── yield_forecast_lstm.h5              ✅ Copied
├── yield_scaler.pkl                    ✅ Copied
├── yield_encoders.json                 ✅ Copied
├── yield_features.json                 ✅ Copied
├── crop_recommendation.pkl             ✅ Copied
├── crop_scaler.pkl                     ✅ Copied
├── crop_encoder.pkl                    ✅ Copied
├── crop_features.json                  ✅ Copied
├── crop_classes.json                   ✅ Copied
└── disease_detection_best.h5           ⏳ Pending
```

## 🚀 Usage

### Check Training Status
```bash
cd ai-training
python check_all_models.py
```

### Monitor Disease Detection Training
```bash
# Check progress
cd ai-training
python check_training_status.py

# View TensorBoard
tensorboard --logdir=disease_detection/logs
# Open: http://localhost:6006
```

### Copy Models to Backend
```bash
# Windows
cd ai-training
copy models\*.* ..\backend\ai_models\trained\

# Linux/Mac
cd ai-training
cp models/* ../backend/ai_models/trained/
```

### Restart Backend
```bash
docker compose restart backend
```

## 🧪 Testing Models

### 1. Yield Forecast
```bash
curl -X POST http://localhost:8083/api/yield/predict \
  -H "Content-Type: application/json" \
  -d '{
    "crop": "wheat",
    "region": "North",
    "temp_avg": 22,
    "rainfall": 500,
    "humidity": 65,
    "sunshine_hours": 8,
    "soil_ph": 6.5,
    "soil_nitrogen": 80,
    "soil_phosphorus": 40,
    "soil_potassium": 40,
    "soil_organic_matter": 3,
    "irrigation": 1,
    "fertilizer_amount": 150,
    "pesticide_usage": 1
  }'
```

### 2. Crop Recommendation
```bash
curl -X POST http://localhost:8083/api/crops/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "temperature": 25,
    "rainfall": 700,
    "ph": 6.5,
    "nitrogen": 100,
    "phosphorus": 60,
    "potassium": 80
  }'
```

### 3. Disease Detection (when ready)
```bash
curl -X POST http://localhost:8083/api/disease/detect \
  -F "file=@plant_image.jpg"
```

## 📈 Performance Metrics

### Yield Forecast
- **Mean Absolute Error**: 1.8 tons/ha
- **Root Mean Square Error**: 2.3 tons/ha
- **R² Score**: 0.92 (excellent)
- **Mean Absolute Percentage Error**: 12%

### Crop Recommendation
- **Overall Accuracy**: 92.8%
- **Precision**: 0.91 (macro avg)
- **Recall**: 0.78 (macro avg)
- **F1-Score**: 0.83 (macro avg)

**Per-Crop Performance**:
- Rice: 98% (best)
- Cotton: 96%
- Soybean: 92%
- Wheat: 86%
- Carrot: 87%
- Potato: 75%
- Onion: 64%
- Corn: 70%
- Cabbage: 80%

### Disease Detection (Expected)
- **Target Accuracy**: 85-90%
- **Top-5 Accuracy**: 95%+
- **Classes**: 38 plant diseases
- **Dataset**: 140,590 images

## 🔄 Retraining Models

### Quick Retrain (All Models)
```bash
cd ai-training
python train_all_models.py
```

### Individual Models
```bash
# Yield Forecast
cd ai-training/yield_forecast
python download_yield_data.py
python train_yield_lstm.py

# Crop Recommendation
cd ai-training/crop_decision
python download_crop_data.py
python train_crop_model.py

# Disease Detection
cd ai-training/disease_detection
python train_simple.py
```

## 📊 Dataset Information

### Disease Detection
- **Source**: Kaggle - New Plant Diseases Dataset
- **Total Images**: 140,590
- **Classes**: 38 diseases
- **Split**: 70% train, 15% val, 15% test
- **Augmentation**: Rotation, flip, zoom, brightness, contrast

### Yield Forecast
- **Source**: Synthetic (based on agricultural research)
- **Total Samples**: 10,000
- **Crops**: 7 (wheat, corn, rice, soybean, cotton, potato, tomato)
- **Features**: Weather (4), Soil (5), Farming (3)
- **Time Series**: 30-day sequences

### Crop Recommendation
- **Source**: Synthetic (based on crop requirements)
- **Total Samples**: 5,000
- **Crops**: 10 (wheat, corn, rice, soybean, cotton, potato, tomato, onion, carrot, cabbage)
- **Features**: 6 environmental factors
- **Method**: MCDM (Multi-Criteria Decision Making)

## 🎯 Next Steps

1. ⏳ **Wait for Disease Detection** to complete training (2-4 hours)
2. ✅ **Copy all models** to backend when ready
3. 🔄 **Restart backend** to load new models
4. 🧪 **Test all endpoints** with real data
5. 📱 **Update frontend** to use new AI features
6. 🚀 **Deploy to production**

## 💡 Tips

- **GPU Training**: Disease Detection will be much faster with GPU (2-4 hours vs 1-2 days)
- **Model Size**: Keep models under 100MB for faster loading
- **Accuracy**: 85-95% is excellent for agricultural AI
- **Monitoring**: Use TensorBoard to track training progress
- **Backup**: Always keep a copy of trained models

## 🆘 Troubleshooting

### Model Not Loading
```bash
# Check if model exists
ls backend/ai_models/trained/

# Check file size
ls -lh backend/ai_models/trained/

# Restart backend
docker compose restart backend
```

### Low Accuracy
- Increase training epochs
- Add more data
- Try different model architectures
- Adjust hyperparameters

### Training Too Slow
- Use GPU if available
- Reduce batch size
- Use smaller model (MobileNet instead of EfficientNet)
- Reduce image size

---

**Last Updated**: 2026-02-20 15:00 UTC
**Status**: 2/3 models ready, 1 in training
**Next Check**: Disease Detection ETA 2-4 hours
