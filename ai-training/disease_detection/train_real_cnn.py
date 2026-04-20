"""
Haqiqiy CNN model - PlantVillage dataset bilan
Production-ready disease detection model
"""
import tensorflow as tf
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout, BatchNormalization
from tensorflow.keras.models import Model
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau, TensorBoard
from tensorflow.keras.optimizers import Adam
import os
from datetime import datetime

# Configuration
IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 50
LEARNING_RATE = 0.001

# Dataset path (PlantVillage yoki custom dataset)
DATASET_PATH = './datasets/plant_disease'

# Create models directory
os.makedirs('models', exist_ok=True)
os.makedirs('logs', exist_ok=True)

print("=" * 60)
print("AgroAI Pro - Disease Detection CNN Training")
print("=" * 60)
print(f"Image Size: {IMG_SIZE}x{IMG_SIZE}")
print(f"Batch Size: {BATCH_SIZE}")
print(f"Epochs: {EPOCHS}")
print("=" * 60)

# Data Augmentation - Professional setup
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=40,
    width_shift_range=0.3,
    height_shift_range=0.3,
    shear_range=0.3,
    zoom_range=0.3,
    horizontal_flip=True,
    vertical_flip=True,
    brightness_range=[0.7, 1.3],
    fill_mode='nearest',
    validation_split=0.2
)

test_datagen = ImageDataGenerator(rescale=1./255)

# Load data
print("\nMa'lumotlar yuklanmoqda...")
train_generator = train_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='training',
    shuffle=True
)

validation_generator = train_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation',
    shuffle=False
)

num_classes = train_generator.num_classes
print(f"\nKategoriyalar soni: {num_classes}")
print(f"Training samples: {train_generator.samples}")
print(f"Validation samples: {validation_generator.samples}")

# Model Architecture - EfficientNetB0 (Better than ResNet50)
print("\nModel yaratilmoqda...")
base_model = EfficientNetB0(
    weights='imagenet',
    include_top=False,
    input_shape=(IMG_SIZE, IMG_SIZE, 3)
)

# Freeze base model initially
base_model.trainable = False

# Custom head
x = base_model.output
x = GlobalAveragePooling2D()(x)
x = BatchNormalization()(x)
x = Dense(512, activation='relu')(x)
x = Dropout(0.5)(x)
x = BatchNormalization()(x)
x = Dense(256, activation='relu')(x)
x = Dropout(0.3)(x)
predictions = Dense(num_classes, activation='softmax')(x)

model = Model(inputs=base_model.input, outputs=predictions)

# Compile
model.compile(
    optimizer=Adam(learning_rate=LEARNING_RATE),
    loss='categorical_crossentropy',
    metrics=['accuracy', 
             tf.keras.metrics.Precision(name='precision'),
             tf.keras.metrics.Recall(name='recall'),
             tf.keras.metrics.AUC(name='auc')]
)

print(f"\nModel parameters: {model.count_params():,}")

# Callbacks
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
callbacks = [
    ModelCheckpoint(
        'models/disease_detection_best.h5',
        monitor='val_accuracy',
        save_best_only=True,
        mode='max',
        verbose=1
    ),
    EarlyStopping(
        monitor='val_loss',
        patience=10,
        restore_best_weights=True,
        verbose=1
    ),
    ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=5,
        min_lr=1e-7,
        verbose=1
    ),
    TensorBoard(
        log_dir=f'logs/disease_{timestamp}',
        histogram_freq=1
    )
]

# Phase 1: Train with frozen base
print("\n" + "=" * 60)
print("PHASE 1: Training with frozen base model")
print("=" * 60)

history1 = model.fit(
    train_generator,
    epochs=20,
    validation_data=validation_generator,
    callbacks=callbacks,
    verbose=1
)

# Phase 2: Fine-tuning
print("\n" + "=" * 60)
print("PHASE 2: Fine-tuning (unfreezing last layers)")
print("=" * 60)

# Unfreeze last 30 layers
base_model.trainable = True
for layer in base_model.layers[:-30]:
    layer.trainable = False

# Recompile with lower learning rate
model.compile(
    optimizer=Adam(learning_rate=LEARNING_RATE/10),
    loss='categorical_crossentropy',
    metrics=['accuracy', 
             tf.keras.metrics.Precision(name='precision'),
             tf.keras.metrics.Recall(name='recall'),
             tf.keras.metrics.AUC(name='auc')]
)

history2 = model.fit(
    train_generator,
    epochs=EPOCHS-20,
    validation_data=validation_generator,
    callbacks=callbacks,
    verbose=1
)

# Save final model
model.save('models/disease_detection_final.h5')
print("\n✓ Model saqlandi: models/disease_detection_final.h5")

# Save class labels
import json
class_labels = {v: k for k, v in train_generator.class_indices.items()}
with open('models/disease_labels.json', 'w') as f:
    json.dump(class_labels, f, indent=2)
print("✓ Labels saqlandi: models/disease_labels.json")

# Evaluation
print("\n" + "=" * 60)
print("FINAL EVALUATION")
print("=" * 60)

results = model.evaluate(validation_generator, verbose=0)
print(f"Validation Loss: {results[0]:.4f}")
print(f"Validation Accuracy: {results[1]:.4f}")
print(f"Validation Precision: {results[2]:.4f}")
print(f"Validation Recall: {results[3]:.4f}")
print(f"Validation AUC: {results[4]:.4f}")

# F1 Score
f1_score = 2 * (results[2] * results[3]) / (results[2] + results[3])
print(f"F1 Score: {f1_score:.4f}")

print("\n" + "=" * 60)
print("Training completed successfully!")
print("=" * 60)
