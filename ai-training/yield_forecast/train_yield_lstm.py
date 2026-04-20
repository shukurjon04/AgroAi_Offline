"""
LSTM Model for Yield Forecasting
Predicts crop yield based on weather, soil, and farming practices
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import json
import joblib

print("🌾 Yield Forecast LSTM Training")
print("=" * 60)

# Check for GPU
gpus = tf.config.list_physical_devices('GPU')
if gpus:
    print(f"✅ Found {len(gpus)} GPU(s)")
    for gpu in gpus:
        tf.config.experimental.set_memory_growth(gpu, True)
else:
    print("⚠️  No GPU found - using CPU")

# Load data
data_dir = Path("../datasets/yield_data")
data_file = data_dir / 'yield_training_data.csv'

if not data_file.exists():
    print(f"\n❌ Data not found!")
    print("   Please run: python download_yield_data.py")
    exit(1)

print(f"\n📂 Loading data from: {data_file}")
df = pd.read_csv(data_file)

print(f"✅ Loaded {len(df):,} samples")
print(f"   Features: {len(df.columns) - 1}")
print(f"   Crops: {df['crop'].nunique()}")

# Prepare data
print("\n🔄 Preparing data...")

# Encode categorical variables
le_crop = LabelEncoder()
le_region = LabelEncoder()

df['crop_encoded'] = le_crop.fit_transform(df['crop'])
df['region_encoded'] = le_region.fit_transform(df['region'])

# Features and target
feature_cols = [
    'crop_encoded', 'region_encoded', 'temp_avg', 'rainfall', 'humidity',
    'sunshine_hours', 'soil_ph', 'soil_nitrogen', 'soil_phosphorus',
    'soil_potassium', 'soil_organic_matter', 'irrigation',
    'fertilizer_amount', 'pesticide_usage'
]

X = df[feature_cols].values
y = df['yield_tons_per_ha'].values

# Split data
X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.3, random_state=42)
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=42)

print(f"   Training samples: {len(X_train):,}")
print(f"   Validation samples: {len(X_val):,}")
print(f"   Test samples: {len(X_test):,}")

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

# Reshape for LSTM (samples, timesteps, features)
X_train_lstm = X_train_scaled.reshape((X_train_scaled.shape[0], 1, X_train_scaled.shape[1]))
X_val_lstm = X_val_scaled.reshape((X_val_scaled.shape[0], 1, X_val_scaled.shape[1]))
X_test_lstm = X_test_scaled.reshape((X_test_scaled.shape[0], 1, X_test_scaled.shape[1]))

# Build LSTM model
print("\n🏗️  Building LSTM model...")

model = keras.Sequential([
    layers.LSTM(128, return_sequences=True, input_shape=(1, len(feature_cols))),
    layers.Dropout(0.3),
    layers.LSTM(64, return_sequences=True),
    layers.Dropout(0.2),
    layers.LSTM(32),
    layers.Dropout(0.2),
    layers.Dense(64, activation='relu'),
    layers.Dense(32, activation='relu'),
    layers.Dense(1)  # Regression output
])

model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=0.001),
    loss='mse',
    metrics=['mae', 'mse']
)

print(f"✅ Model created: {model.count_params():,} parameters")
model.summary()

# Create models directory
models_dir = Path("../models")
models_dir.mkdir(exist_ok=True)

# Callbacks
callbacks = [
    keras.callbacks.ModelCheckpoint(
        str(models_dir / 'yield_forecast_lstm.h5'),
        save_best_only=True,
        monitor='val_loss',
        verbose=1
    ),
    keras.callbacks.EarlyStopping(
        patience=15,
        restore_best_weights=True,
        monitor='val_loss',
        verbose=1
    ),
    keras.callbacks.ReduceLROnPlateau(
        factor=0.5,
        patience=5,
        min_lr=1e-7,
        monitor='val_loss',
        verbose=1
    )
]

# Train
print("\n🎯 Starting training...")
print("=" * 60)

history = model.fit(
    X_train_lstm, y_train,
    validation_data=(X_val_lstm, y_val),
    epochs=100,
    batch_size=32,
    callbacks=callbacks,
    verbose=1
)

# Evaluate
print("\n📊 Evaluating on test set...")
test_loss, test_mae, test_mse = model.evaluate(X_test_lstm, y_test, verbose=1)

# Make predictions
y_pred = model.predict(X_test_lstm).flatten()

# Calculate metrics
from sklearn.metrics import r2_score, mean_absolute_percentage_error

r2 = r2_score(y_test, y_pred)
mape = mean_absolute_percentage_error(y_test, y_pred) * 100

print("\n" + "=" * 60)
print("🎉 Training Complete!")
print(f"   Test MAE: {test_mae:.2f} tons/ha")
print(f"   Test RMSE: {np.sqrt(test_mse):.2f} tons/ha")
print(f"   R² Score: {r2:.4f}")
print(f"   MAPE: {mape:.2f}%")

# Save artifacts
print(f"\n💾 Saving model and artifacts...")

# Save scaler
scaler_file = models_dir / 'yield_scaler.pkl'
joblib.dump(scaler, scaler_file)
print(f"   Scaler: {scaler_file}")

# Save encoders
encoders = {
    'crop': le_crop.classes_.tolist(),
    'region': le_region.classes_.tolist()
}
encoders_file = models_dir / 'yield_encoders.json'
with open(encoders_file, 'w') as f:
    json.dump(encoders, f, indent=2)
print(f"   Encoders: {encoders_file}")

# Save feature names
features_file = models_dir / 'yield_features.json'
with open(features_file, 'w') as f:
    json.dump(feature_cols, f, indent=2)
print(f"   Features: {features_file}")

print(f"\n✅ Model saved to: {models_dir / 'yield_forecast_lstm.h5'}")

print("\n🚀 Next Steps:")
print("1. Copy model to backend: copy ../models/yield_forecast_lstm.h5 ../../backend/ai_models/trained/")
print("2. Copy artifacts: copy ../models/yield_*.* ../../backend/ai_models/trained/")
print("3. Test the model in your application!")
