"""
Download and prepare crop recommendation datasets
Uses MCDM (Multi-Criteria Decision Making) approach
"""

import pandas as pd
import numpy as np
from pathlib import Path
import json

print("🌱 Crop Recommendation Data Preparation")
print("=" * 60)

# Create data directory
data_dir = Path("../datasets/crop_data")
data_dir.mkdir(parents=True, exist_ok=True)

# Define crop database with requirements
CROP_DATABASE = {
    'wheat': {
        'temp_min': 15, 'temp_max': 25, 'temp_optimal': 20,
        'rainfall_min': 300, 'rainfall_max': 800, 'rainfall_optimal': 500,
        'ph_min': 6.0, 'ph_max': 7.5, 'ph_optimal': 6.5,
        'nitrogen': 80, 'phosphorus': 40, 'potassium': 40,
        'water_requirement': 'moderate',
        'growing_season': 120,  # days
        'profit_per_ha': 1500,  # USD
        'market_demand': 'high',
        'disease_resistance': 'moderate'
    },
    'corn': {
        'temp_min': 20, 'temp_max': 30, 'temp_optimal': 25,
        'rainfall_min': 500, 'rainfall_max': 1000, 'rainfall_optimal': 700,
        'ph_min': 5.8, 'ph_max': 7.0, 'ph_optimal': 6.5,
        'nitrogen': 120, 'phosphorus': 60, 'potassium': 60,
        'water_requirement': 'high',
        'growing_season': 100,
        'profit_per_ha': 2000,
        'market_demand': 'high',
        'disease_resistance': 'moderate'
    },
    'rice': {
        'temp_min': 20, 'temp_max': 35, 'temp_optimal': 27,
        'rainfall_min': 1000, 'rainfall_max': 2000, 'rainfall_optimal': 1500,
        'ph_min': 5.5, 'ph_max': 7.0, 'ph_optimal': 6.0,
        'nitrogen': 100, 'phosphorus': 50, 'potassium': 50,
        'water_requirement': 'very_high',
        'growing_season': 120,
        'profit_per_ha': 1800,
        'market_demand': 'very_high',
        'disease_resistance': 'low'
    },
    'soybean': {
        'temp_min': 20, 'temp_max': 30, 'temp_optimal': 25,
        'rainfall_min': 450, 'rainfall_max': 700, 'rainfall_optimal': 550,
        'ph_min': 6.0, 'ph_max': 7.0, 'ph_optimal': 6.5,
        'nitrogen': 40, 'phosphorus': 60, 'potassium': 80,
        'water_requirement': 'moderate',
        'growing_season': 90,
        'profit_per_ha': 1200,
        'market_demand': 'high',
        'disease_resistance': 'high'
    },
    'cotton': {
        'temp_min': 21, 'temp_max': 35, 'temp_optimal': 28,
        'rainfall_min': 500, 'rainfall_max': 1000, 'rainfall_optimal': 700,
        'ph_min': 5.8, 'ph_max': 8.0, 'ph_optimal': 6.5,
        'nitrogen': 100, 'phosphorus': 50, 'potassium': 50,
        'water_requirement': 'high',
        'growing_season': 150,
        'profit_per_ha': 2500,
        'market_demand': 'high',
        'disease_resistance': 'moderate'
    },
    'potato': {
        'temp_min': 15, 'temp_max': 25, 'temp_optimal': 20,
        'rainfall_min': 500, 'rainfall_max': 750, 'rainfall_optimal': 600,
        'ph_min': 5.0, 'ph_max': 6.5, 'ph_optimal': 5.5,
        'nitrogen': 120, 'phosphorus': 80, 'potassium': 150,
        'water_requirement': 'high',
        'growing_season': 90,
        'profit_per_ha': 3000,
        'market_demand': 'high',
        'disease_resistance': 'low'
    },
    'tomato': {
        'temp_min': 18, 'temp_max': 27, 'temp_optimal': 22,
        'rainfall_min': 400, 'rainfall_max': 600, 'rainfall_optimal': 500,
        'ph_min': 6.0, 'ph_max': 7.0, 'ph_optimal': 6.5,
        'nitrogen': 150, 'phosphorus': 100, 'potassium': 200,
        'water_requirement': 'high',
        'growing_season': 80,
        'profit_per_ha': 4000,
        'market_demand': 'very_high',
        'disease_resistance': 'low'
    },
    'onion': {
        'temp_min': 13, 'temp_max': 24, 'temp_optimal': 18,
        'rainfall_min': 350, 'rainfall_max': 550, 'rainfall_optimal': 450,
        'ph_min': 6.0, 'ph_max': 7.5, 'ph_optimal': 6.5,
        'nitrogen': 100, 'phosphorus': 50, 'potassium': 100,
        'water_requirement': 'moderate',
        'growing_season': 100,
        'profit_per_ha': 2200,
        'market_demand': 'high',
        'disease_resistance': 'moderate'
    },
    'carrot': {
        'temp_min': 16, 'temp_max': 21, 'temp_optimal': 18,
        'rainfall_min': 350, 'rainfall_max': 500, 'rainfall_optimal': 400,
        'ph_min': 5.5, 'ph_max': 7.0, 'ph_optimal': 6.0,
        'nitrogen': 80, 'phosphorus': 60, 'potassium': 120,
        'water_requirement': 'moderate',
        'growing_season': 70,
        'profit_per_ha': 1800,
        'market_demand': 'moderate',
        'disease_resistance': 'high'
    },
    'cabbage': {
        'temp_min': 15, 'temp_max': 20, 'temp_optimal': 17,
        'rainfall_min': 380, 'rainfall_max': 500, 'rainfall_optimal': 450,
        'ph_min': 6.0, 'ph_max': 7.5, 'ph_optimal': 6.5,
        'nitrogen': 120, 'phosphorus': 80, 'potassium': 100,
        'water_requirement': 'moderate',
        'growing_season': 90,
        'profit_per_ha': 1600,
        'market_demand': 'moderate',
        'disease_resistance': 'moderate'
    }
}

# Save crop database
crop_db_file = data_dir / 'crop_database.json'
with open(crop_db_file, 'w') as f:
    json.dump(CROP_DATABASE, f, indent=2)

print(f"✅ Crop database saved: {crop_db_file}")
print(f"   Total crops: {len(CROP_DATABASE)}")

# Generate training data for ML model
print("\n📊 Generating training data...")

def generate_crop_recommendation_data(num_samples=5000):
    """Generate synthetic crop recommendation data"""
    
    data = []
    
    for i in range(num_samples):
        # Random environmental conditions
        temp = np.random.uniform(10, 40)
        rainfall = np.random.uniform(200, 2000)
        ph = np.random.uniform(4.5, 8.5)
        nitrogen = np.random.uniform(20, 150)
        phosphorus = np.random.uniform(20, 120)
        potassium = np.random.uniform(20, 200)
        
        # Calculate suitability scores for each crop
        scores = {}
        for crop, requirements in CROP_DATABASE.items():
            # Temperature score
            temp_score = 1.0 - abs(temp - requirements['temp_optimal']) / 20
            temp_score = max(0, temp_score)
            
            # Rainfall score
            rainfall_score = 1.0 - abs(rainfall - requirements['rainfall_optimal']) / 1000
            rainfall_score = max(0, rainfall_score)
            
            # pH score
            ph_score = 1.0 - abs(ph - requirements['ph_optimal']) / 2
            ph_score = max(0, ph_score)
            
            # Nutrient scores
            n_score = min(nitrogen / requirements['nitrogen'], 1.0)
            p_score = min(phosphorus / requirements['phosphorus'], 1.0)
            k_score = min(potassium / requirements['potassium'], 1.0)
            
            # Overall score
            overall_score = (
                temp_score * 0.25 +
                rainfall_score * 0.25 +
                ph_score * 0.15 +
                n_score * 0.15 +
                p_score * 0.10 +
                k_score * 0.10
            )
            
            scores[crop] = overall_score
        
        # Best crop
        best_crop = max(scores, key=scores.get)
        
        data.append({
            'temperature': round(temp, 2),
            'rainfall': round(rainfall, 2),
            'ph': round(ph, 2),
            'nitrogen': round(nitrogen, 2),
            'phosphorus': round(phosphorus, 2),
            'potassium': round(potassium, 2),
            'recommended_crop': best_crop,
            'suitability_score': round(scores[best_crop], 3)
        })
    
    return pd.DataFrame(data)

df = generate_crop_recommendation_data(5000)

# Save training data
train_file = data_dir / 'crop_recommendation_data.csv'
df.to_csv(train_file, index=False)

print(f"✅ Training data created: {train_file}")
print(f"   Total samples: {len(df):,}")
print(f"   Features: {len(df.columns) - 2}")

# Show statistics
print("\n📊 Dataset Statistics:")
print(df.describe())

print("\n🌱 Crop Distribution:")
print(df['recommended_crop'].value_counts())

print("\n" + "=" * 60)
print("🎉 Crop Recommendation Data Ready!")
print(f"📂 Location: {data_dir}")
print("\n🚀 Next Steps:")
print("1. Run: python train_crop_model.py")
print("2. Model will be saved to: ../models/crop_recommendation.pkl")
