"""
Train Crop Recommendation Model
Uses Random Forest + MCDM approach
"""

import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import json

print("🌱 Crop Recommendation Model Training")
print("=" * 60)

# Load data
data_dir = Path("../datasets/crop_data")
data_file = data_dir / 'crop_recommendation_data.csv'

if not data_file.exists():
    print(f"\n❌ Data not found!")
    print("   Please run: python download_crop_data.py")
    exit(1)

print(f"\n📂 Loading data from: {data_file}")
df = pd.read_csv(data_file)

print(f"✅ Loaded {len(df):,} samples")
print(f"   Features: 6 (temperature, rainfall, pH, N, P, K)")
print(f"   Crops: {df['recommended_crop'].nunique()}")

# Prepare data
print("\n🔄 Preparing data...")

feature_cols = ['temperature', 'rainfall', 'ph', 'nitrogen', 'phosphorus', 'potassium']
X = df[feature_cols].values
y = df['recommended_crop'].values

# Encode labels
le = LabelEncoder()
y_encoded = le.fit_transform(y)

# Split data
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded
)
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp
)

print(f"   Training samples: {len(X_train):,}")
print(f"   Validation samples: {len(X_val):,}")
print(f"   Test samples: {len(X_test):,}")

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

# Train Random Forest model
print("\n🏗️  Training Random Forest model...")

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=20,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1,
    verbose=1
)

model.fit(X_train_scaled, y_train)

print(f"✅ Model trained!")

# Evaluate
print("\n📊 Evaluating model...")

# Validation accuracy
y_val_pred = model.predict(X_val_scaled)
val_accuracy = accuracy_score(y_val, y_val_pred)
print(f"   Validation Accuracy: {val_accuracy*100:.2f}%")

# Test accuracy
y_test_pred = model.predict(X_test_scaled)
test_accuracy = accuracy_score(y_test, y_test_pred)
print(f"   Test Accuracy: {test_accuracy*100:.2f}%")

# Classification report
print("\n📋 Classification Report:")
print(classification_report(y_test, y_test_pred, target_names=le.classes_))

# Feature importance
print("\n🔍 Feature Importance:")
feature_importance = pd.DataFrame({
    'feature': feature_cols,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)

for idx, row in feature_importance.iterrows():
    print(f"   {row['feature']}: {row['importance']:.4f}")

# Save model and artifacts
print("\n💾 Saving model and artifacts...")

models_dir = Path("../models")
models_dir.mkdir(exist_ok=True)

# Save model
model_file = models_dir / 'crop_recommendation.pkl'
joblib.dump(model, model_file)
print(f"   Model: {model_file}")

# Save scaler
scaler_file = models_dir / 'crop_scaler.pkl'
joblib.dump(scaler, scaler_file)
print(f"   Scaler: {scaler_file}")

# Save label encoder
encoder_file = models_dir / 'crop_encoder.pkl'
joblib.dump(le, encoder_file)
print(f"   Encoder: {encoder_file}")

# Save feature names
features_file = models_dir / 'crop_features.json'
with open(features_file, 'w') as f:
    json.dump(feature_cols, f, indent=2)
print(f"   Features: {features_file}")

# Save crop classes
classes_file = models_dir / 'crop_classes.json'
with open(classes_file, 'w') as f:
    json.dump(le.classes_.tolist(), f, indent=2)
print(f"   Classes: {classes_file}")

print("\n" + "=" * 60)
print("🎉 Training Complete!")
print(f"   Test Accuracy: {test_accuracy*100:.2f}%")
print(f"   Model saved to: {model_file}")

print("\n🚀 Next Steps:")
print("1. Copy model to backend: copy ../models/crop_*.* ../../backend/ai_models/trained/")
print("2. Test the model in your application!")
print("\n✨ All AI models are ready for deployment!")
