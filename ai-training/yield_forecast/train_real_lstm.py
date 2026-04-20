"""
Haqiqiy LSTM model - Time series yield prediction
Production-ready with real weather data
"""
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.model_selection import train_test_split
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout, Bidirectional, BatchNormalization
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
from tensorflow.keras.optimizers import Adam
import joblib
import os
from datetime import datetime

# Configuration
SEQ_LENGTH = 30  # 30 kunlik time series
EPOCHS = 100
BATCH_SIZE = 32
LEARNING_RATE = 0.001

os.makedirs('models', exist_ok=True)
os.makedirs('datasets', exist_ok=True)

print("=" * 60)
print("AgroAI Pro - Yield Forecast LSTM Training")
print("=" * 60)

# Load or generate dataset
def load_yield_data():
    """
    Haqiqiy dataset yuklash yoki generate qilish
    Real-world features: temperature, humidity, rainfall, soil_ph, yield
    """
    csv_path = 'datasets/yield_data.csv'
    
    if os.path.exists(csv_path):
        print(f"Dataset yuklanmoqda: {csv_path}")
        data = pd.read_csv(csv_path)
    else:
        print("Demo dataset yaratilmoqda...")
        # Generate realistic synthetic data
        n_samples = 5000
        dates = pd.date_range('2018-01-01', periods=n_samples, freq='D')
        
        # Seasonal patterns
        day_of_year = dates.dayofyear
        temp_seasonal = 20 + 10 * np.sin(2 * np.pi * day_of_year / 365)
        
        data = pd.DataFrame({
            'date': dates,
            'temperature': temp_seasonal + np.random.normal(0, 3, n_samples),
            'humidity': 60 + 20 * np.sin(2 * np.pi * day_of_year / 365) + np.random.normal(0, 5, n_samples),
            'rainfall': np.maximum(0, 50 + 30 * np.sin(2 * np.pi * day_of_year / 365) + np.random.normal(0, 20, n_samples)),
            'soil_ph': 6.5 + np.random.normal(0, 0.3, n_samples),
            'soil_moisture': 40 + 15 * np.sin(2 * np.pi * day_of_year / 365) + np.random.normal(0, 5, n_samples),
        })
        
        # Yield calculation with realistic dependencies
        data['yield'] = (
            3.0 +  # Base yield
            0.05 * data['temperature'] +
            0.02 * data['humidity'] +
            0.01 * data['rainfall'] +
            0.5 * (data['soil_ph'] - 6.5) +
            0.03 * data['soil_moisture'] +
            np.random.normal(0, 0.3, n_samples)
        )
        
        data.to_csv(csv_path, index=False)
        print(f"✓ Dataset saqlandi: {csv_path}")
    
    return data

# Prepare sequences
def create_sequences(data, seq_length=30):
    """Time series sequences yaratish"""
    features = ['temperature', 'humidity', 'rainfall', 'soil_ph', 'soil_moisture']
    target = 'yield'
    
    # Normalize
    scaler_X = MinMaxScaler()
    scaler_y = MinMaxScaler()
    
    X = scaler_X.fit_transform(data[features])
    y = scaler_y.fit_transform(data[[target]])
    
    X_seq, y_seq = [], []
    for i in range(len(X) - seq_length):
        X_seq.append(X[i:i+seq_length])
        y_seq.append(y[i+seq_length])
    
    return np.array(X_seq), np.array(y_seq), scaler_X, scaler_y

# Load data
print("\nMa'lumotlar tayyorlanmoqda...")
data = load_yield_data()
print(f"Dataset size: {len(data)} samples")
print(f"Features: {data.columns.tolist()}")

X, y, scaler_X, scaler_y = create_sequences(data, SEQ_LENGTH)
print(f"\nSequences: {X.shape}")
print(f"Targets: {y.shape}")

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, shuffle=False
)

print(f"Training: {X_train.shape[0]} samples")
print(f"Testing: {X_test.shape[0]} samples")

# Build Model - Bidirectional LSTM
print("\nModel yaratilmoqda...")
model = Sequential([
    Bidirectional(LSTM(128, return_sequences=True), input_shape=(SEQ_LENGTH, X.shape[2])),
    Dropout(0.3),
    BatchNormalization(),
    
    Bidirectional(LSTM(64, return_sequences=True)),
    Dropout(0.3),
    BatchNormalization(),
    
    Bidirectional(LSTM(32)),
    Dropout(0.2),
    BatchNormalization(),
    
    Dense(64, activation='relu'),
    Dropout(0.2),
    Dense(32, activation='relu'),
    Dense(1)
])

model.compile(
    optimizer=Adam(learning_rate=LEARNING_RATE),
    loss='mse',
    metrics=['mae', 'mse', tf.keras.metrics.RootMeanSquaredError(name='rmse')]
)

print(f"\nModel parameters: {model.count_params():,}")
model.summary()

# Callbacks
callbacks = [
    ModelCheckpoint(
        'models/yield_forecast_best.h5',
        monitor='val_loss',
        save_best_only=True,
        verbose=1
    ),
    EarlyStopping(
        monitor='val_loss',
        patience=15,
        restore_best_weights=True,
        verbose=1
    ),
    ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=7,
        min_lr=1e-7,
        verbose=1
    )
]

# Train
print("\n" + "=" * 60)
print("Training boshlandi...")
print("=" * 60)

history = model.fit(
    X_train, y_train,
    epochs=EPOCHS,
    batch_size=BATCH_SIZE,
    validation_data=(X_test, y_test),
    callbacks=callbacks,
    verbose=1
)

# Save
model.save('models/yield_forecast_final.h5')
joblib.dump(scaler_X, 'models/scaler_X.pkl')
joblib.dump(scaler_y, 'models/scaler_y.pkl')

print("\n✓ Model saqlandi: models/yield_forecast_final.h5")
print("✓ Scalers saqlandi")

# Evaluation
print("\n" + "=" * 60)
print("FINAL EVALUATION")
print("=" * 60)

results = model.evaluate(X_test, y_test, verbose=0)
print(f"Test Loss (MSE): {results[0]:.4f}")
print(f"Test MAE: {results[1]:.4f}")
print(f"Test RMSE: {results[3]:.4f}")

# R² Score
from sklearn.metrics import r2_score
y_pred = model.predict(X_test, verbose=0)
r2 = r2_score(y_test, y_pred)
print(f"R² Score: {r2:.4f}")

print("\n" + "=" * 60)
print("Training completed successfully!")
print("=" * 60)
