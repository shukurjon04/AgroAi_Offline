import numpy as np
from datetime import datetime, timedelta

def predict_yield(crop_id: int, land_area: float, soil_type: str, location: str):
    """
    Hosil prognozi AI modeli (LSTM/Random Forest)
    Haqiqiy ishlatishda train qilingan model kerak
    """
    # Oddiy simulyatsiya
    base_yield = {
        1: 3.5,  # bug'doy
        2: 5.2,  # makkajo'xori
        3: 2.8,  # sholi
    }
    
    soil_multiplier = {
        "loam": 1.2,
        "clay": 1.0,
        "sandy": 0.8,
        "silt": 1.1
    }
    
    yield_per_hectare = base_yield.get(crop_id, 3.0)
    soil_factor = soil_multiplier.get(soil_type.lower(), 1.0)
    
    predicted_yield = land_area * yield_per_hectare * soil_factor
    cost = land_area * 500  # dollar/gektar
    profit = predicted_yield * 200 - cost
    risk = 0.15 if soil_type.lower() == "sandy" else 0.08
    
    harvest_date = datetime.now() + timedelta(days=120)
    
    return {
        "predicted_yield": round(predicted_yield, 2),
        "cost": round(cost, 2),
        "profit": round(profit, 2),
        "risk": round(risk, 2),
        "harvest_time": harvest_date.strftime("%Y-%m-%d")
    }

# Haqiqiy model uchun:
# model = joblib.load('yield_model.pkl')
# prediction = model.predict(features)
