# AgroAI Pro - Integration Guide

Professional Frontend + Real ML Models

## 🎨 Frontend Features (GitHub loyihasidan)

### Design System
- Modern, clean UI with Tailwind CSS
- Responsive design (mobile, tablet, desktop)
- Professional color scheme (emerald green theme)
- Smooth animations and transitions
- Lucide React icons

### Components
1. **Dashboard** - Analytics va statistika
2. **Disease Scanner** - AI kasallik aniqlash
3. **Smart Advisor** - Qaror qabul qilish tizimi
4. **Crop Recommendation** - Ekin tanlash
5. **Yield Forecast** - Hosil prognozi
6. **Telegram Bot Info** - Bot integratsiyasi

## 🤖 ML Models (Production-Ready)

### 1. Disease Detection CNN
**Model:** EfficientNetB0 (Transfer Learning)
**Dataset:** PlantVillage (54,000+ images)
**Performance:**
- Accuracy: ~92-95%
- Precision: ~91%
- Recall: ~93%
- F1 Score: ~92%

**Features:**
- 38 kasallik kategoriyasi
- Real-time inference
- Confidence scoring
- Treatment recommendations

**Training:**
```bash
cd ai-training/disease_detection
python train_real_cnn.py
```

### 2. Yield Forecast LSTM
**Model:** Bidirectional LSTM
**Features:** Temperature, Humidity, Rainfall, Soil pH, Soil Moisture
**Performance:**
- RMSE: ~0.4-0.6
- MAE: ~0.3-0.5
- R²: ~0.85-0.90

**Features:**
- 30-day time series prediction
- Multi-feature analysis
- Seasonal patterns
- Weather integration

**Training:**
```bash
cd ai-training/yield_forecast
python train_real_lstm.py
```

### 3. Crop Decision MCDM
**Models:** GradientBoosting + RandomForest
**Outputs:** Yield, Profit, Risk predictions
**Performance:**
- R²: ~0.88
- Multi-criteria optimization

## 🔗 Backend Integration

### API Endpoints

#### Authentication
```
POST /api/auth/register
POST /api/auth/login
```

#### Disease Detection
```
POST /api/disease/detect
Content-Type: multipart/form-data
Body: file (image)

Response:
{
  "disease_name": "Leaf Blight",
  "confidence": 0.92,
  "severity": "medium",
  "treatment": "Apply fungicide..."
}
```

#### Yield Forecast
```
POST /api/forecast/predict
Body: {
  "crop_id": 1,
  "land_area": 10.5,
  "soil_type": "loam",
  "location": "Tashkent"
}

Response:
{
  "predicted_yield": 35.2,
  "cost": 5250.0,
  "profit": 12000.0,
  "risk": 0.08,
  "harvest_time": "2024-06-15"
}
```

#### Crop Recommendation
```
POST /api/decision/recommend
Body: {
  "land_area": 10,
  "soil_type": "loam",
  "location": "Fergana",
  "budget": 5000,
  "goal": "max_profit"
}

Response:
{
  "recommended_crop": "makkajo'xori",
  "expected_yield": 52.0,
  "cost": 6000.0,
  "profit": 15360.0,
  "risk": 0.12,
  "harvest_months": 3
}
```

## 📦 Installation & Setup

### 1. Backend Setup
```bash
cd backend
pip install -r requirements.txt

# Database migration
python -c "from database import engine, Base; Base.metadata.create_all(bind=engine)"

# Start server
uvicorn main:app --reload
```

### 2. Frontend Setup
```bash
cd frontend
npm install
npm start
```

### 3. Train ML Models
```bash
# Windows
scripts\train_all_models.bat

# Linux/Mac
bash scripts/train_all_models.sh
```

### 4. Docker (All Services)
```bash
docker-compose up -d
```

## 🎯 Frontend-Backend Connection

### API Service (frontend/src/services/api.js)
```javascript
import axios from 'axios';

const API_URL = 'http://localhost:8000';

export const diseaseAPI = {
  detect: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return axios.post(`${API_URL}/api/disease/detect`, formData);
  }
};
```

### Component Usage
```javascript
import { diseaseAPI } from '../services/api';

const handleSubmit = async () => {
  const response = await diseaseAPI.detect(file);
  setResult(response.data);
};
```

## 🔄 Data Flow

```
User Upload Image
    ↓
Frontend (React)
    ↓
API Request (axios)
    ↓
Backend (FastAPI)
    ↓
ML Model (TensorFlow/PyTorch)
    ↓
Prediction Result
    ↓
JSON Response
    ↓
Frontend Display
```

## 📊 Model Deployment

### Production Models Location
```
backend/ai_models/trained/
├── disease_detection_best.h5      # CNN model
├── disease_labels.json            # Class labels
├── yield_forecast_best.h5         # LSTM model
├── scaler_X.pkl                   # Feature scaler
├── scaler_y.pkl                   # Target scaler
├── crop_yield_model.pkl           # Yield predictor
├── crop_profit_model.pkl          # Profit predictor
└── crop_risk_model.pkl            # Risk predictor
```

### Auto-Update Pipeline
```bash
# Airflow (recommended)
cd ai-training/auto_train_pipeline
docker-compose -f docker-compose.airflow.yml up -d

# Cron (simple)
python cron_train.py
```

## 🎨 UI Customization

### Color Theme
```css
Primary: #10b981 (Emerald)
Secondary: #3b82f6 (Blue)
Warning: #f59e0b (Amber)
Danger: #ef4444 (Red)
Background: #f8fafc (Slate)
```

### Typography
```css
Font Family: Inter, sans-serif
Headings: 700-900 weight
Body: 400-600 weight
```

## 🚀 Performance Optimization

### Frontend
- Code splitting
- Lazy loading
- Image optimization
- Caching strategies

### Backend
- Model caching
- Async processing
- Connection pooling
- Response compression

### ML Models
- Model quantization
- Batch inference
- GPU acceleration
- Model pruning

## 📱 Mobile Responsiveness

All components are fully responsive:
- Mobile: < 768px
- Tablet: 768px - 1024px
- Desktop: > 1024px

## 🔐 Security

- JWT authentication
- CORS configuration
- Input validation
- SQL injection prevention
- XSS protection

## 📈 Monitoring

### Metrics to Track
- API response time
- Model inference time
- Prediction accuracy
- User engagement
- Error rates

### Tools
- TensorBoard (training)
- Prometheus (metrics)
- Grafana (visualization)
- Sentry (error tracking)

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

### Model Tests
```bash
cd ai-training
python -m pytest tests/
```

## 📚 Documentation

- API Docs: http://localhost:8000/docs
- Swagger UI: http://localhost:8000/redoc
- Frontend: http://localhost:3000

## 🎓 Training Resources

### Datasets
- PlantVillage: https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
- Weather Data: OpenWeather API
- Custom: Farmer submissions

### Model Architectures
- EfficientNet: https://arxiv.org/abs/1905.11946
- LSTM: https://www.bioinf.jku.at/publications/older/2604.pdf
- MCDM: Multi-Criteria Decision Making

## 🤝 Contributing

1. Fork repository
2. Create feature branch
3. Train and test models
4. Submit pull request

## 📞 Support

- GitHub Issues
- Email: support@agroai.uz
- Telegram: @agroai_support

## 🎉 Success Metrics

- Disease Detection: 92%+ accuracy
- Yield Prediction: <0.5 RMSE
- User Satisfaction: 4.5+ stars
- Response Time: <2s
