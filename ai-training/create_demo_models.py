"""
Demo AI Modellarni Yaratish
Bu script tez test qilish uchun oddiy demo modellar yaratadi
"""
import numpy as np
import json
import os
from pathlib import Path

# TensorFlow import
try:
    import tensorflow as tf
    from tensorflow import keras
    print("✅ TensorFlow yuklandi")
except ImportError:
    print("❌ TensorFlow o'rnatilmagan. pip install tensorflow")
    exit(1)

# Scikit-learn import
try:
    from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
    import joblib
    print("✅ Scikit-learn yuklandi")
except ImportError:
    print("❌ Scikit-learn o'rnatilmagan. pip install scikit-learn")
    exit(1)

def create_disease_detection_model():
    """Demo CNN model - Kasallik aniqlash"""
    print("\n🔬 Kasallik aniqlash modeli yaratilmoqda...")
    
    # Simple CNN model
    model = keras.Sequential([
        keras.layers.Input(shape=(224, 224, 3)),
        keras.layers.Conv2D(32, (3, 3), activation='relu'),
        keras.layers.MaxPooling2D((2, 2)),
        keras.layers.Conv2D(64, (3, 3), activation='relu'),
        keras.layers.MaxPooling2D((2, 2)),
        keras.layers.Conv2D(64, (3, 3), activation='relu'),
        keras.layers.Flatten(),
        keras.layers.Dense(64, activation='relu'),
        keras.layers.Dropout(0.5),
        keras.layers.Dense(38, activation='softmax')  # 38 kasallik kategoriyasi
    ])
    
    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # Save model
    model_path = 'models/disease_detection_best.h5'
    model.save(model_path)
    print(f"✅ Model saqlandi: {model_path}")
    
    # Create labels
    labels = {
        str(i): f"disease_class_{i}" for i in range(38)
    }
    labels['0'] = 'healthy'
    labels['1'] = 'leaf_blight'
    labels['2'] = 'rust'
    labels['3'] = 'powdery_mildew'
    labels['4'] = 'bacterial_spot'
    
    labels_path = 'models/disease_labels.json'
    with open(labels_path, 'w') as f:
        json.dump(labels, f, indent=2)
    print(f"✅ Labels saqlandi: {labels_path}")
    
    return model

def create_yield_forecast_model():
    """Demo LSTM model - Hosil prognozi"""
    print("\n📊 Hosil prognozi modeli yaratilmoqda...")
    
    # Simple LSTM model
    model = keras.Sequential([
        keras.layers.Input(shape=(30, 4)),  # 30 days, 4 features
        keras.layers.LSTM(64, return_sequences=True),
        keras.layers.Dropout(0.3),
        keras.layers.LSTM(32),
        keras.layers.Dropout(0.2),
        keras.layers.Dense(16, activation='relu'),
        keras.layers.Dense(1)
    ])
    
    model.compile(
        optimizer='adam',
        loss='mse',
        metrics=['mae']
    )
    
    # Save model
    model_path = 'models/yield_forecast_best.h5'
    model.save(model_path)
    print(f"✅ Model saqlandi: {model_path}")
    
    # Create dummy scalers
    from sklearn.preprocessing import StandardScaler
    
    scaler_X = StandardScaler()
    scaler_y = StandardScaler()
    
    # Fit with dummy data
    dummy_X = np.random.randn(100, 4)
    dummy_y = np.random.randn(100, 1)
    
    scaler_X.fit(dummy_X)
    scaler_y.fit(dummy_y)
    
    joblib.dump(scaler_X, 'models/scaler_X.pkl')
    joblib.dump(scaler_y, 'models/scaler_y.pkl')
    print("✅ Scalers saqlandi")
    
    return model

def create_crop_decision_models():
    """Demo MCDM models - Ekin tanlash"""
    print("\n🎯 Ekin tanlash modellari yaratilmoqda...")
    
    # Dummy training data
    X_train = np.random.randn(100, 5)  # 5 features
    y_yield = np.random.randn(100)
    y_profit = np.random.randn(100)
    y_risk = np.random.rand(100)
    
    # Yield model
    yield_model = GradientBoostingRegressor(n_estimators=50, random_state=42)
    yield_model.fit(X_train, y_yield)
    joblib.dump(yield_model, 'models/crop_yield_model.pkl')
    print("✅ Yield model saqlandi")
    
    # Profit model
    profit_model = GradientBoostingRegressor(n_estimators=50, random_state=42)
    profit_model.fit(X_train, y_profit)
    joblib.dump(profit_model, 'models/crop_profit_model.pkl')
    print("✅ Profit model saqlandi")
    
    # Risk model
    risk_model = RandomForestRegressor(n_estimators=50, random_state=42)
    risk_model.fit(X_train, y_risk)
    joblib.dump(risk_model, 'models/crop_risk_model.pkl')
    print("✅ Risk model saqlandi")
    
    return yield_model, profit_model, risk_model

def copy_to_backend():
    """Modellarni backend ga ko'chirish"""
    print("\n📦 Modellar backend ga ko'chirilmoqda...")
    
    import shutil
    
    source_dir = Path('models')
    target_dir = Path('../backend/ai_models/trained')
    
    # Create target directory if not exists
    target_dir.mkdir(parents=True, exist_ok=True)
    
    # Copy all files
    for file in source_dir.glob('*'):
        if file.is_file():
            shutil.copy2(file, target_dir / file.name)
            print(f"✅ Ko'chirildi: {file.name}")

def main():
    """Main function"""
    print("=" * 60)
    print("🚀 AgroAI Pro - Demo Modellar Yaratish")
    print("=" * 60)
    
    # Change to ai-training directory
    os.chdir(Path(__file__).parent)
    
    # Create models directory
    Path('models').mkdir(exist_ok=True)
    
    try:
        # Create models
        create_disease_detection_model()
        create_yield_forecast_model()
        create_crop_decision_models()
        
        # Copy to backend
        copy_to_backend()
        
        print("\n" + "=" * 60)
        print("✅ BARCHA MODELLAR MUVAFFAQIYATLI YARATILDI!")
        print("=" * 60)
        print("\n📝 Keyingi qadamlar:")
        print("1. Backend API ni test qiling: http://localhost:8000/docs")
        print("2. Frontend ni ishga tushiring: npm start")
        print("3. Haqiqiy modellarni o'qitish uchun:")
        print("   - python disease_detection/train_real_cnn.py")
        print("   - python yield_forecast/train_real_lstm.py")
        print("   - python crop_decision/train_mcdm.py")
        
    except Exception as e:
        print(f"\n❌ Xatolik: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
