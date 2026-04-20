"""
Simplified CNN Training Script - Works on CPU and GPU
Trains on the 140K+ plant disease dataset
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import os
from pathlib import Path
from datetime import datetime
import json

# Configuration
CONFIG = {
    "model_name": "PlantDisease_CNN",
    "input_shape": (224, 224, 3),  # Smaller for faster training
    "batch_size": 32,
    "epochs": 50,  # Start with 50, can increase later
    "initial_lr": 0.001,
}

print("🚀 Plant Disease Detection Training")
print("=" * 60)
print(f"📊 Configuration:")
for key, value in CONFIG.items():
    print(f"   {key}: {value}")

# Check for GPU
gpus = tf.config.list_physical_devices('GPU')
if gpus:
    print(f"\n✅ Found {len(gpus)} GPU(s) - Training will be fast!")
    for gpu in gpus:
        tf.config.experimental.set_memory_growth(gpu, True)
else:
    print("\n⚠️  No GPU found - Training on CPU (will be slower)")

# Dataset path
data_dir = Path("../datasets/plant_diseases")

if not data_dir.exists():
    print(f"\n❌ Dataset not found at: {data_dir}")
    print("   Please run: python ../datasets/extract_and_organize.py")
    exit(1)

print(f"\n📂 Loading dataset from: {data_dir}")

# Load datasets
train_ds = tf.keras.preprocessing.image_dataset_from_directory(
    data_dir / 'train',
    image_size=CONFIG["input_shape"][:2],
    batch_size=CONFIG["batch_size"],
    label_mode='categorical',
    shuffle=True,
    seed=42
)

val_ds = tf.keras.preprocessing.image_dataset_from_directory(
    data_dir / 'val',
    image_size=CONFIG["input_shape"][:2],
    batch_size=CONFIG["batch_size"],
    label_mode='categorical',
    shuffle=False
)

test_ds = tf.keras.preprocessing.image_dataset_from_directory(
    data_dir / 'test',
    image_size=CONFIG["input_shape"][:2],
    batch_size=CONFIG["batch_size"],
    label_mode='categorical',
    shuffle=False
)

# Get class names and count
class_names = train_ds.class_names
num_classes = len(class_names)
CONFIG["num_classes"] = num_classes

print(f"✅ Dataset loaded successfully!")
print(f"   Classes: {num_classes}")
print(f"   Training batches: {len(train_ds)}")
print(f"   Validation batches: {len(val_ds)}")
print(f"   Test batches: {len(test_ds)}")

# Optimize performance
AUTOTUNE = tf.data.AUTOTUNE
train_ds = train_ds.cache().prefetch(buffer_size=AUTOTUNE)
val_ds = val_ds.cache().prefetch(buffer_size=AUTOTUNE)
test_ds = test_ds.cache().prefetch(buffer_size=AUTOTUNE)

# Create model using MobileNetV2 (efficient and accurate)
print("\n🏗️  Building model...")

base_model = tf.keras.applications.MobileNetV2(
    input_shape=CONFIG["input_shape"],
    include_top=False,
    weights='imagenet'
)

# Freeze base model initially
base_model.trainable = False

# Build model
inputs = keras.Input(shape=CONFIG["input_shape"])

# Data augmentation
x = layers.RandomFlip("horizontal")(inputs)
x = layers.RandomRotation(0.2)(x)
x = layers.RandomZoom(0.2)(x)

# Preprocessing
x = tf.keras.applications.mobilenet_v2.preprocess_input(x)

# Base model
x = base_model(x, training=False)

# Classification head
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dropout(0.3)(x)
x = layers.Dense(512, activation='relu')(x)
x = layers.Dropout(0.2)(x)
outputs = layers.Dense(num_classes, activation='softmax')(x)

model = keras.Model(inputs, outputs)

print(f"✅ Model created: {model.count_params():,} parameters")

# Compile model
model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=CONFIG["initial_lr"]),
    loss='categorical_crossentropy',
    metrics=['accuracy', 'top_k_categorical_accuracy']
)

# Create models directory
models_dir = Path("../models")
models_dir.mkdir(exist_ok=True)

# Callbacks
callbacks = [
    keras.callbacks.ModelCheckpoint(
        str(models_dir / 'disease_detection_best.h5'),
        save_best_only=True,
        monitor='val_accuracy',
        verbose=1
    ),
    keras.callbacks.EarlyStopping(
        patience=10,
        restore_best_weights=True,
        monitor='val_accuracy',
        verbose=1
    ),
    keras.callbacks.ReduceLROnPlateau(
        factor=0.5,
        patience=3,
        min_lr=1e-7,
        monitor='val_loss',
        verbose=1
    ),
    keras.callbacks.TensorBoard(
        log_dir=f'logs/{datetime.now().strftime("%Y%m%d-%H%M%S")}',
        histogram_freq=1
    ),
    keras.callbacks.CSVLogger(
        str(models_dir / 'training_history.csv')
    )
]

# Train model
print("\n🎯 Starting training...")
print("=" * 60)

history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=CONFIG["epochs"],
    callbacks=callbacks,
    verbose=1
)

# Evaluate on test set
print("\n📊 Evaluating on test set...")
test_loss, test_acc, test_top5 = model.evaluate(test_ds, verbose=1)

print("\n" + "=" * 60)
print("🎉 Training Complete!")
print(f"   Test Accuracy: {test_acc*100:.2f}%")
print(f"   Top-5 Accuracy: {test_top5*100:.2f}%")
print(f"   Test Loss: {test_loss:.4f}")
print(f"\n💾 Model saved to: {models_dir / 'disease_detection_best.h5'}")

# Save class names
with open(models_dir / 'class_names.json', 'w') as f:
    json.dump(class_names, f, indent=2)

print(f"📝 Class names saved to: {models_dir / 'class_names.json'}")

# Save training config
with open(models_dir / 'training_config.json', 'w') as f:
    json.dump(CONFIG, f, indent=2)

print(f"⚙️  Config saved to: {models_dir / 'training_config.json'}")

print("\n🚀 Next Steps:")
print("1. View training progress: tensorboard --logdir=logs")
print("2. Copy model to backend: copy ../models/disease_detection_best.h5 ../../backend/ai_models/trained/")
print("3. Test the model in your application!")
print("\n✨ Great job! Your AI model is ready!")
