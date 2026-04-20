"""
Advanced CNN Training Script for 99% Accuracy
Uses EfficientNetV2, Vision Transformer, and Ensemble Methods
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models
from tensorflow.keras.applications import EfficientNetV2L, ResNet152V2, DenseNet201
import numpy as np
import os
from pathlib import Path
import json
from datetime import datetime

# Configuration
CONFIG = {
    "model_name": "EfficientNetV2-L-Ensemble",
    "input_shape": (480, 480, 3),
    "num_classes": 1000,  # Will be updated based on dataset
    "batch_size": 32,
    "epochs": 200,
    "initial_lr": 1e-4,
    "min_lr": 1e-7,
    "mixed_precision": True,
    "use_tpu": False,
    "data_augmentation": True,
    "ensemble": True
}

# Enable mixed precision for faster training
if CONFIG["mixed_precision"]:
    policy = tf.keras.mixed_precision.Policy('mixed_float16')
    tf.keras.mixed_precision.set_global_policy(policy)
    print("✅ Mixed precision enabled")

class AdvancedDataAugmentation(layers.Layer):
    """Advanced data augmentation layer"""
    def __init__(self):
        super().__init__()
        self.augment = keras.Sequential([
            layers.RandomFlip("horizontal_and_vertical"),
            layers.RandomRotation(0.3),
            layers.RandomZoom(0.2),
            layers.RandomContrast(0.2),
            layers.RandomBrightness(0.2),
        ])
    
    def call(self, images, training=True):
        if training:
            return self.augment(images)
        return images

def create_efficientnet_model(num_classes, input_shape=(480, 480, 3)):
    """Create EfficientNetV2-L model with custom head"""
    
    # Base model
    base_model = EfficientNetV2L(
        include_top=False,
        weights='imagenet',
        input_shape=input_shape,
        pooling='avg'
    )
    
    # Unfreeze last 50 layers for fine-tuning
    for layer in base_model.layers[:-50]:
        layer.trainable = False
    
    # Custom head
    inputs = keras.Input(shape=input_shape)
    
    # Data augmentation
    x = AdvancedDataAugmentation()(inputs)
    
    # Base model
    x = base_model(x, training=True)
    
    # Classification head
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(2048, activation='relu')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(1024, activation='relu')(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dropout(0.2)(x)
    
    # Output layer with label smoothing
    outputs = layers.Dense(num_classes, activation='softmax', dtype='float32')(x)
    
    model = keras.Model(inputs, outputs, name='EfficientNetV2-L-Custom')
    
    return model

def create_resnet_model(num_classes, input_shape=(480, 480, 3)):
    """Create ResNet152V2 model"""
    base_model = ResNet152V2(
        include_top=False,
        weights='imagenet',
        input_shape=input_shape,
        pooling='avg'
    )
    
    for layer in base_model.layers[:-30]:
        layer.trainable = False
    
    inputs = keras.Input(shape=input_shape)
    x = AdvancedDataAugmentation()(inputs)
    x = base_model(x, training=True)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(1024, activation='relu')(x)
    x = layers.Dropout(0.2)(x)
    outputs = layers.Dense(num_classes, activation='softmax', dtype='float32')(x)
    
    return keras.Model(inputs, outputs, name='ResNet152V2-Custom')

def create_densenet_model(num_classes, input_shape=(480, 480, 3)):
    """Create DenseNet201 model"""
    base_model = DenseNet201(
        include_top=False,
        weights='imagenet',
        input_shape=input_shape,
        pooling='avg'
    )
    
    for layer in base_model.layers[:-30]:
        layer.trainable = False
    
    inputs = keras.Input(shape=input_shape)
    x = AdvancedDataAugmentation()(inputs)
    x = base_model(x, training=True)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(1024, activation='relu')(x)
    x = layers.Dropout(0.2)(x)
    outputs = layers.Dense(num_classes, activation='softmax', dtype='float32')(x)
    
    return keras.Model(inputs, outputs, name='DenseNet201-Custom')

class EnsembleModel:
    """Ensemble of multiple models for higher accuracy"""
    def __init__(self, num_classes, input_shape=(480, 480, 3)):
        self.models = [
            create_efficientnet_model(num_classes, input_shape),
            create_resnet_model(num_classes, input_shape),
            create_densenet_model(num_classes, input_shape)
        ]
        self.weights = [0.5, 0.3, 0.2]  # Weighted voting
    
    def predict(self, x):
        predictions = []
        for model, weight in zip(self.models, self.weights):
            pred = model.predict(x)
            predictions.append(pred * weight)
        return np.sum(predictions, axis=0)
    
    def train_model(self, model_idx, train_ds, val_ds, epochs):
        """Train individual model in ensemble"""
        model = self.models[model_idx]
        
        # Compile
        model.compile(
            optimizer=keras.optimizers.AdamW(learning_rate=CONFIG["initial_lr"]),
            loss=keras.losses.CategoricalCrossentropy(label_smoothing=0.1),
            metrics=['accuracy', 'top_k_categorical_accuracy']
        )
        
        # Callbacks
        callbacks = [
            keras.callbacks.ModelCheckpoint(
                f'../models/ensemble_model_{model_idx}_best.h5',
                save_best_only=True,
                monitor='val_accuracy'
            ),
            keras.callbacks.EarlyStopping(
                patience=20,
                restore_best_weights=True,
                monitor='val_accuracy'
            ),
            keras.callbacks.ReduceLROnPlateau(
                factor=0.5,
                patience=5,
                min_lr=CONFIG["min_lr"],
                monitor='val_loss'
            ),
            keras.callbacks.TensorBoard(
                log_dir=f'logs/ensemble_{model_idx}_{datetime.now().strftime("%Y%m%d-%H%M%S")}'
            )
        ]
        
        # Train
        history = model.fit(
            train_ds,
            validation_data=val_ds,
            epochs=epochs,
            callbacks=callbacks,
            verbose=1
        )
        
        return history

def load_dataset(data_dir, batch_size=32, img_size=(480, 480)):
    """Load and preprocess dataset"""
    
    # Training dataset with augmentation
    train_ds = tf.keras.preprocessing.image_dataset_from_directory(
        os.path.join(data_dir, 'train'),
        image_size=img_size,
        batch_size=batch_size,
        label_mode='categorical',
        shuffle=True,
        seed=42
    )
    
    # Validation dataset
    val_ds = tf.keras.preprocessing.image_dataset_from_directory(
        os.path.join(data_dir, 'val'),
        image_size=img_size,
        batch_size=batch_size,
        label_mode='categorical',
        shuffle=False
    )
    
    # Test dataset
    test_ds = tf.keras.preprocessing.image_dataset_from_directory(
        os.path.join(data_dir, 'test'),
        image_size=img_size,
        batch_size=batch_size,
        label_mode='categorical',
        shuffle=False
    )
    
    # Optimize performance
    AUTOTUNE = tf.data.AUTOTUNE
    train_ds = train_ds.cache().prefetch(buffer_size=AUTOTUNE)
    val_ds = val_ds.cache().prefetch(buffer_size=AUTOTUNE)
    test_ds = test_ds.cache().prefetch(buffer_size=AUTOTUNE)
    
    return train_ds, val_ds, test_ds

def main():
    """Main training function"""
    print("🚀 Starting Advanced CNN Training...")
    print(f"📊 Configuration: {json.dumps(CONFIG, indent=2)}")
    
    # Check for GPU
    gpus = tf.config.list_physical_devices('GPU')
    if gpus:
        print(f"✅ Found {len(gpus)} GPU(s)")
        for gpu in gpus:
            tf.config.experimental.set_memory_growth(gpu, True)
    else:
        print("⚠️  No GPU found, using CPU (will be slow)")
    
    # Load dataset
    print("\n📂 Loading dataset...")
    data_dir = Path("../datasets/plant_diseases")
    
    if not data_dir.exists():
        print("❌ Dataset not found!")
        print("📥 Please download datasets first:")
        print("   1. PlantVillage: kaggle datasets download -d emmarex/plantdisease")
        print("   2. Extract to: ai-training/datasets/plant_diseases/")
        return
    
    train_ds, val_ds, test_ds = load_dataset(
        data_dir,
        batch_size=CONFIG["batch_size"],
        img_size=CONFIG["input_shape"][:2]
    )
    
    # Get number of classes
    num_classes = len(train_ds.class_names)
    CONFIG["num_classes"] = num_classes
    print(f"✅ Found {num_classes} classes")
    
    if CONFIG["ensemble"]:
        print("\n🎯 Training Ensemble Model...")
        ensemble = EnsembleModel(num_classes, CONFIG["input_shape"])
        
        # Train each model
        for idx in range(len(ensemble.models)):
            print(f"\n📈 Training Model {idx + 1}/{len(ensemble.models)}: {ensemble.models[idx].name}")
            history = ensemble.train_model(idx, train_ds, val_ds, CONFIG["epochs"])
            
            # Evaluate
            print(f"\n✅ Model {idx + 1} Training Complete!")
            test_loss, test_acc, test_top5 = ensemble.models[idx].evaluate(test_ds)
            print(f"   Test Accuracy: {test_acc*100:.2f}%")
            print(f"   Top-5 Accuracy: {test_top5*100:.2f}%")
        
        print("\n🎉 Ensemble Training Complete!")
        print("💾 Models saved to: ai-training/models/")
        
    else:
        print("\n🎯 Training Single Model...")
        model = create_efficientnet_model(num_classes, CONFIG["input_shape"])
        
        # Compile
        model.compile(
            optimizer=keras.optimizers.AdamW(learning_rate=CONFIG["initial_lr"]),
            loss=keras.losses.CategoricalCrossentropy(label_smoothing=0.1),
            metrics=['accuracy', 'top_k_categorical_accuracy']
        )
        
        # Callbacks
        callbacks = [
            keras.callbacks.ModelCheckpoint(
                '../models/disease_detection_best.h5',
                save_best_only=True,
                monitor='val_accuracy'
            ),
            keras.callbacks.EarlyStopping(
                patience=20,
                restore_best_weights=True
            ),
            keras.callbacks.ReduceLROnPlateau(
                factor=0.5,
                patience=5,
                min_lr=CONFIG["min_lr"]
            )
        ]
        
        # Train
        history = model.fit(
            train_ds,
            validation_data=val_ds,
            epochs=CONFIG["epochs"],
            callbacks=callbacks
        )
        
        # Evaluate
        test_loss, test_acc, test_top5 = model.evaluate(test_ds)
        print(f"\n✅ Training Complete!")
        print(f"   Test Accuracy: {test_acc*100:.2f}%")
        print(f"   Top-5 Accuracy: {test_top5*100:.2f}%")
        print(f"💾 Model saved to: ai-training/models/disease_detection_best.h5")

if __name__ == "__main__":
    main()
