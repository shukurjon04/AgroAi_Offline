import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping
import joblib
import os

# CPU xotira optimizatsiyasi
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
tf.config.threading.set_intra_op_parallelism_threads(2)
tf.config.threading.set_inter_op_parallelism_threads(2)

# Dataset yuklash
def load_data():
    """
    Hosil ma'lumotlarini yuklash
    Columns: date, crop_type, soil_type, temperature, humidity, rainfall, yield
    """
    # Demo data (haqiqiy ishlatishda CSV/Database dan yuklash)
    data = pd.DataFrame({
        'date': pd.date_range('2020-01-01', periods=1000, freq='D'),
        'crop_type': np.random.choice(['wheat', 'corn', 'rice'], 1000),
        'temperature': np.random.uniform(15, 35, 1000),
        'humidity': np.random.uniform(40, 90, 1000),
        'rainfall': np.random.uniform(0, 100, 1000),
        'soil_ph': np.random.uniform(5.5, 7.5, 1000),
        'yield': np.random.uniform(2, 6, 1000)
    })
    return data

def prepare_sequences(data, seq_length=30):
    """Time series uchun ketma-ketlik yaratish"""
    features = ['temperature', 'humidity', 'rainfall', 'soil_ph']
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

# Data tayyorlash
print("Ma'lumotlar yuklanmoqda...")
data = load_data()
X, y, scaler_X, scaler_y = prepare_sequences(data, seq_length=30)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# LSTM Model (xotira tejovchi versiya)
model = Sequential([
    LSTM(64, return_sequences=True, input_shape=(X_train.shape[1], X_train.shape[2])),  # 128 -> 64
    Dropout(0.3),
    LSTM(32),  # 64 -> 32, return_sequences=False
    Dropout(0.2),
    Dense(16, activation='relu'),
    Dense(1)
])

model.compile(
    optimizer='adam',
    loss='mse',
    metrics=['mae', 'mse']
)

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
        restore_best_weights=True
    )
]

# Train
print("Training boshlandi...")
history = model.fit(
    X_train, y_train,
    epochs=100,
    batch_size=16,  # 32 -> 16 (xotira tejash)
    validation_data=(X_test, y_test),
    callbacks=callbacks,
    verbose=1
)

# Save
model.save('models/yield_forecast_final.h5')
joblib.dump(scaler_X, 'models/scaler_X.pkl')
joblib.dump(scaler_y, 'models/scaler_y.pkl')

# Evaluate
test_loss, test_mae, test_mse = model.evaluate(X_test, y_test)
print(f"\nTest MAE: {test_mae:.4f}")
print(f"Test RMSE: {np.sqrt(test_mse):.4f}")

print("Model saqlandi!")
