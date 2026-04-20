"""
Check status of all AI models
"""

from pathlib import Path
import json

print("🔍 AI Models Status Check")
print("=" * 60)

models_dir = Path("models")

# Expected models
expected_models = {
    'Disease Detection': {
        'file': 'disease_detection_best.h5',
        'type': 'CNN (TensorFlow)',
        'accuracy_target': '85-90%',
        'classes': 38,
        'artifacts': ['class_names.json', 'training_config.json']
    },
    'Yield Forecast': {
        'file': 'yield_forecast_lstm.h5',
        'type': 'LSTM (TensorFlow)',
        'accuracy_target': 'MAE < 2 tons/ha',
        'classes': 7,
        'artifacts': ['yield_scaler.pkl', 'yield_encoders.json', 'yield_features.json']
    },
    'Crop Recommendation': {
        'file': 'crop_recommendation.pkl',
        'type': 'Random Forest (Scikit-learn)',
        'accuracy_target': '90-95%',
        'classes': 10,
        'artifacts': ['crop_scaler.pkl', 'crop_encoder.pkl', 'crop_features.json', 'crop_classes.json']
    }
}

print("\n📊 Model Status:\n")

trained_count = 0
total_count = len(expected_models)

for model_name, info in expected_models.items():
    model_file = models_dir / info['file']
    
    if model_file.exists():
        size_mb = model_file.stat().st_size / (1024 * 1024)
        print(f"✅ {model_name}")
        print(f"   File: {info['file']} ({size_mb:.2f} MB)")
        print(f"   Type: {info['type']}")
        print(f"   Target: {info['accuracy_target']}")
        print(f"   Classes: {info['classes']}")
        
        # Check artifacts
        missing_artifacts = []
        for artifact in info['artifacts']:
            if not (models_dir / artifact).exists():
                missing_artifacts.append(artifact)
        
        if missing_artifacts:
            print(f"   ⚠️  Missing artifacts: {', '.join(missing_artifacts)}")
        else:
            print(f"   ✅ All artifacts present")
        
        trained_count += 1
    else:
        print(f"❌ {model_name}")
        print(f"   File: {info['file']} (NOT FOUND)")
        print(f"   Status: Not trained yet")
    
    print()

# Summary
print("=" * 60)
print(f"📈 Progress: {trained_count}/{total_count} models trained ({trained_count*100//total_count}%)")

if trained_count == total_count:
    print("\n🎉 All models are ready!")
    print("\n🚀 Deployment Steps:")
    print("1. Copy models to backend:")
    print("   Windows: copy models\\*.* ..\\backend\\ai_models\\trained\\")
    print("   Linux: cp models/* ../backend/ai_models/trained/")
    print("\n2. Restart backend:")
    print("   docker compose restart backend")
    print("\n3. Test endpoints:")
    print("   - Disease Detection: POST /api/disease/detect")
    print("   - Yield Forecast: POST /api/yield/predict")
    print("   - Crop Recommendation: POST /api/crops/recommend")
elif trained_count > 0:
    print("\n⏳ Some models are still training...")
    print("   Check progress with: python check_training_status.py")
else:
    print("\n⚠️  No models trained yet!")
    print("   Start training: python train_all_models.py")

print("\n✨ Status check complete!")
