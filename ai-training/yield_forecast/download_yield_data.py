"""
Download and prepare yield forecast datasets
Combines weather data, soil data, and historical yield data
"""

import pandas as pd
import numpy as np
from pathlib import Path
import requests
import json
from datetime import datetime, timedelta

print("🌾 Yield Forecast Data Preparation")
print("=" * 60)

# Create data directory
data_dir = Path("../datasets/yield_data")
data_dir.mkdir(parents=True, exist_ok=True)

# Generate synthetic historical yield data (for demo)
# In production, this would come from real agricultural databases
def generate_yield_data(num_samples=10000):
    """Generate synthetic yield data for training"""
    
    print("\n📊 Generating synthetic yield data...")
    
    crops = ['wheat', 'corn', 'rice', 'soybean', 'cotton', 'potato', 'tomato']
    regions = ['North', 'South', 'East', 'West', 'Central']
    
    data = []
    
    for i in range(num_samples):
        crop = np.random.choice(crops)
        region = np.random.choice(regions)
        
        # Weather features (last 90 days average)
        temp_avg = np.random.uniform(15, 35)  # Celsius
        rainfall = np.random.uniform(0, 200)  # mm
        humidity = np.random.uniform(40, 90)  # %
        sunshine_hours = np.random.uniform(4, 12)  # hours/day
        
        # Soil features
        soil_ph = np.random.uniform(5.5, 8.0)
        soil_nitrogen = np.random.uniform(20, 100)  # kg/ha
        soil_phosphorus = np.random.uniform(10, 50)  # kg/ha
        soil_potassium = np.random.uniform(50, 200)  # kg/ha
        soil_organic_matter = np.random.uniform(1, 5)  # %
        
        # Farming practices
        irrigation = np.random.choice([0, 1])  # 0=rainfed, 1=irrigated
        fertilizer_amount = np.random.uniform(50, 300)  # kg/ha
        pesticide_usage = np.random.choice([0, 1, 2])  # 0=none, 1=moderate, 2=high
        
        # Calculate yield (simplified model)
        base_yield = {
            'wheat': 4.0, 'corn': 8.0, 'rice': 6.0, 
            'soybean': 3.0, 'cotton': 2.5, 'potato': 25.0, 'tomato': 40.0
        }[crop]
        
        # Yield influenced by factors
        yield_factor = 1.0
        yield_factor *= (1 + (temp_avg - 25) * 0.01)  # Temperature effect
        yield_factor *= (1 + rainfall * 0.002)  # Rainfall effect
        yield_factor *= (1 + soil_nitrogen * 0.003)  # Nitrogen effect
        yield_factor *= (1 + irrigation * 0.2)  # Irrigation boost
        yield_factor *= (1 + fertilizer_amount * 0.001)  # Fertilizer effect
        
        # Add some randomness
        yield_factor *= np.random.uniform(0.8, 1.2)
        
        actual_yield = base_yield * yield_factor
        
        data.append({
            'crop': crop,
            'region': region,
            'temp_avg': round(temp_avg, 2),
            'rainfall': round(rainfall, 2),
            'humidity': round(humidity, 2),
            'sunshine_hours': round(sunshine_hours, 2),
            'soil_ph': round(soil_ph, 2),
            'soil_nitrogen': round(soil_nitrogen, 2),
            'soil_phosphorus': round(soil_phosphorus, 2),
            'soil_potassium': round(soil_potassium, 2),
            'soil_organic_matter': round(soil_organic_matter, 2),
            'irrigation': irrigation,
            'fertilizer_amount': round(fertilizer_amount, 2),
            'pesticide_usage': pesticide_usage,
            'yield_tons_per_ha': round(actual_yield, 2)
        })
    
    df = pd.DataFrame(data)
    return df

# Generate data
print("\n🔄 Creating dataset...")
df = generate_yield_data(10000)

# Save to CSV
train_file = data_dir / 'yield_training_data.csv'
df.to_csv(train_file, index=False)

print(f"✅ Dataset created: {train_file}")
print(f"   Total samples: {len(df):,}")
print(f"   Features: {len(df.columns) - 1}")
print(f"   Crops: {df['crop'].nunique()}")

# Show statistics
print("\n📊 Dataset Statistics:")
print(df.describe())

print("\n📈 Yield by Crop (tons/ha):")
print(df.groupby('crop')['yield_tons_per_ha'].agg(['mean', 'min', 'max']).round(2))

# Create time series data for LSTM
print("\n📅 Creating time series data for LSTM...")

def create_time_series_data(df, sequence_length=30):
    """Create sequences for LSTM training"""
    
    # Sort by crop and create sequences
    sequences = []
    
    for crop in df['crop'].unique():
        crop_data = df[df['crop'] == crop].copy()
        crop_data = crop_data.sort_values('temp_avg')  # Sort by temperature as proxy for time
        
        # Create sequences
        for i in range(len(crop_data) - sequence_length):
            seq = crop_data.iloc[i:i+sequence_length]
            target = crop_data.iloc[i+sequence_length]['yield_tons_per_ha']
            
            sequences.append({
                'crop': crop,
                'sequence_data': seq.drop(['crop', 'region', 'yield_tons_per_ha'], axis=1).values.tolist(),
                'target_yield': target
            })
    
    return sequences

sequences = create_time_series_data(df, sequence_length=30)
print(f"✅ Created {len(sequences):,} time series sequences")

# Save sequences
sequences_file = data_dir / 'yield_sequences.json'
with open(sequences_file, 'w') as f:
    json.dump(sequences, f)

print(f"💾 Sequences saved to: {sequences_file}")

print("\n" + "=" * 60)
print("🎉 Yield Forecast Data Ready!")
print(f"📂 Location: {data_dir}")
print("\n🚀 Next Steps:")
print("1. Run: python train_yield_lstm.py")
print("2. Model will be saved to: ../models/yield_forecast_lstm.h5")
