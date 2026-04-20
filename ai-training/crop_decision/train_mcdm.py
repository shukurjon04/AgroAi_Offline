"""
Multi-Criteria Decision Making + Regression
Ekin tanlash uchun model
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split, cross_val_score
import joblib

def load_crop_data():
    """Ekin ma'lumotlarini yuklash"""
    # Demo data
    data = pd.DataFrame({
        'land_area': np.random.uniform(1, 100, 1000),
        'soil_type': np.random.choice(['loam', 'clay', 'sandy', 'silt'], 1000),
        'temperature': np.random.uniform(15, 35, 1000),
        'rainfall': np.random.uniform(300, 1500, 1000),
        'humidity': np.random.uniform(40, 90, 1000),
        'soil_ph': np.random.uniform(5.5, 7.5, 1000),
        'budget': np.random.uniform(500, 10000, 1000),
        'crop': np.random.choice(['wheat', 'corn', 'rice', 'cotton'], 1000),
        'yield': np.random.uniform(2, 8, 1000),
        'profit': np.random.uniform(1000, 20000, 1000),
        'risk': np.random.uniform(0.05, 0.25, 1000)
    })
    return data

def prepare_features(data):
    """Feature engineering"""
    # Encode categorical
    le_soil = LabelEncoder()
    le_crop = LabelEncoder()
    
    data['soil_encoded'] = le_soil.fit_transform(data['soil_type'])
    data['crop_encoded'] = le_crop.fit_transform(data['crop'])
    
    # Features
    features = ['land_area', 'soil_encoded', 'temperature', 'rainfall', 
                'humidity', 'soil_ph', 'budget']
    
    X = data[features]
    y_yield = data['yield']
    y_profit = data['profit']
    y_risk = data['risk']
    
    # Normalize
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    return X_scaled, y_yield, y_profit, y_risk, scaler, le_soil, le_crop

# Load data
print("Ma'lumotlar yuklanmoqda...")
data = load_crop_data()
X, y_yield, y_profit, y_risk, scaler, le_soil, le_crop = prepare_features(data)

# Split
X_train, X_test, y_yield_train, y_yield_test = train_test_split(X, y_yield, test_size=0.2, random_state=42)
_, _, y_profit_train, y_profit_test = train_test_split(X, y_profit, test_size=0.2, random_state=42)
_, _, y_risk_train, y_risk_test = train_test_split(X, y_risk, test_size=0.2, random_state=42)

# Models (xotira tejovchi versiya)
print("Modellar o'qitilmoqda...")

# Yield prediction
model_yield = GradientBoostingRegressor(n_estimators=100, max_depth=4, random_state=42)  # 200->100, 5->4
model_yield.fit(X_train, y_yield_train)

# Profit prediction
model_profit = GradientBoostingRegressor(n_estimators=100, max_depth=4, random_state=42)  # 200->100, 5->4
model_profit.fit(X_train, y_profit_train)

# Risk prediction
model_risk = RandomForestRegressor(n_estimators=100, max_depth=4, random_state=42)  # 200->100, 5->4
model_risk.fit(X_train, y_risk_train)

# Evaluate
yield_score = model_yield.score(X_test, y_yield_test)
profit_score = model_profit.score(X_test, y_profit_test)
risk_score = model_risk.score(X_test, y_risk_test)

print(f"\nYield R²: {yield_score:.4f}")
print(f"Profit R²: {profit_score:.4f}")
print(f"Risk R²: {risk_score:.4f}")

# Save models
joblib.dump(model_yield, 'models/crop_yield_model.pkl')
joblib.dump(model_profit, 'models/crop_profit_model.pkl')
joblib.dump(model_risk, 'models/crop_risk_model.pkl')
joblib.dump(scaler, 'models/crop_scaler.pkl')
joblib.dump(le_soil, 'models/soil_encoder.pkl')
joblib.dump(le_crop, 'models/crop_encoder.pkl')

print("Modellar saqlandi!")
