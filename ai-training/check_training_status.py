"""
Quick script to check training status
"""

import os
from pathlib import Path
import json

print("🔍 Training Status Check")
print("=" * 60)

# Check if training is running
models_dir = Path("models")
if models_dir.exists():
    # Check for saved models
    model_files = list(models_dir.glob("*.h5"))
    if model_files:
        print(f"✅ Found {len(model_files)} model file(s):")
        for f in model_files:
            size_mb = f.stat().st_size / (1024 * 1024)
            print(f"   - {f.name} ({size_mb:.2f} MB)")
    
    # Check training history
    history_file = models_dir / "training_history.csv"
    if history_file.exists():
        print(f"\n📊 Training history found:")
        with open(history_file, 'r') as f:
            lines = f.readlines()
            print(f"   Epochs completed: {len(lines) - 1}")
            if len(lines) > 1:
                print(f"   Last line: {lines[-1].strip()}")
    
    # Check config
    config_file = models_dir / "training_config.json"
    if config_file.exists():
        with open(config_file, 'r') as f:
            config = json.load(f)
        print(f"\n⚙️  Training configuration:")
        for key, value in config.items():
            print(f"   {key}: {value}")
else:
    print("⏳ Training not started yet or models directory not created")

# Check logs
logs_dir = Path("disease_detection/logs")
if logs_dir.exists():
    log_dirs = list(logs_dir.iterdir())
    if log_dirs:
        print(f"\n📝 Found {len(log_dirs)} training log(s)")
        print(f"   Latest: {log_dirs[-1].name}")
        print(f"\n💡 View logs with: tensorboard --logdir=disease_detection/logs")

print("\n" + "=" * 60)
print("💡 Tips:")
print("   - Training 140K images takes 2-4 hours with GPU")
print("   - Training 140K images takes 1-2 days with CPU")
print("   - Check progress: tensorboard --logdir=disease_detection/logs")
print("   - Model will be saved to: models/disease_detection_best.h5")
