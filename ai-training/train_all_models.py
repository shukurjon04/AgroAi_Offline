"""
Train All AI Models
Runs all training scripts in sequence
"""

import subprocess
import sys
from pathlib import Path
from datetime import datetime

print("🚀 Training All AI Models")
print("=" * 60)
print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()

# Training tasks
tasks = [
    {
        'name': 'Disease Detection (CNN)',
        'data_script': None,  # Already downloaded
        'train_script': 'disease_detection/train_simple.py',
        'duration': '2-4 hours (GPU) or 1-2 days (CPU)',
        'output': 'models/disease_detection_best.h5'
    },
    {
        'name': 'Yield Forecast (LSTM)',
        'data_script': 'yield_forecast/download_yield_data.py',
        'train_script': 'yield_forecast/train_yield_lstm.py',
        'duration': '30-60 minutes',
        'output': 'models/yield_forecast_lstm.h5'
    },
    {
        'name': 'Crop Recommendation (Random Forest)',
        'data_script': 'crop_decision/download_crop_data.py',
        'train_script': 'crop_decision/train_crop_model.py',
        'duration': '5-10 minutes',
        'output': 'models/crop_recommendation.pkl'
    }
]

results = []

for i, task in enumerate(tasks, 1):
    print(f"\n{'='*60}")
    print(f"📊 Task {i}/{len(tasks)}: {task['name']}")
    print(f"⏱️  Expected duration: {task['duration']}")
    print(f"💾 Output: {task['output']}")
    print('='*60)
    
    try:
        # Download data if needed
        if task['data_script']:
            print(f"\n📥 Downloading/preparing data...")
            result = subprocess.run(
                [sys.executable, task['data_script']],
                capture_output=True,
                text=True
            )
            
            if result.returncode != 0:
                print(f"❌ Data preparation failed!")
                print(result.stderr)
                results.append({'task': task['name'], 'status': 'FAILED', 'stage': 'data'})
                continue
            
            print(result.stdout)
        
        # Train model
        print(f"\n🎯 Training model...")
        result = subprocess.run(
            [sys.executable, task['train_script']],
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
            print(f"❌ Training failed!")
            print(result.stderr)
            results.append({'task': task['name'], 'status': 'FAILED', 'stage': 'training'})
            continue
        
        print(result.stdout)
        
        # Check if output file exists
        output_path = Path(task['output'])
        if output_path.exists():
            print(f"✅ Model saved successfully!")
            results.append({'task': task['name'], 'status': 'SUCCESS'})
        else:
            print(f"⚠️  Training completed but output file not found")
            results.append({'task': task['name'], 'status': 'WARNING'})
    
    except Exception as e:
        print(f"❌ Error: {e}")
        results.append({'task': task['name'], 'status': 'ERROR', 'error': str(e)})

# Summary
print("\n" + "="*60)
print("📊 TRAINING SUMMARY")
print("="*60)

for result in results:
    status_emoji = {
        'SUCCESS': '✅',
        'FAILED': '❌',
        'WARNING': '⚠️',
        'ERROR': '💥'
    }.get(result['status'], '❓')
    
    print(f"{status_emoji} {result['task']}: {result['status']}")
    if 'stage' in result:
        print(f"   Failed at: {result['stage']}")
    if 'error' in result:
        print(f"   Error: {result['error']}")

print("\n" + "="*60)
print(f"⏰ Finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# Check success rate
success_count = sum(1 for r in results if r['status'] == 'SUCCESS')
total_count = len(results)

print(f"\n🎯 Success Rate: {success_count}/{total_count} ({success_count*100//total_count}%)")

if success_count == total_count:
    print("\n🎉 All models trained successfully!")
    print("\n🚀 Next Steps:")
    print("1. Copy models to backend:")
    print("   copy models\\*.* ..\\backend\\ai_models\\trained\\")
    print("2. Restart backend:")
    print("   docker compose restart backend")
    print("3. Test all AI features in your application!")
else:
    print("\n⚠️  Some models failed to train. Check the logs above.")

print("\n✨ Training pipeline complete!")
