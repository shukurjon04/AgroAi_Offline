"""
Production-ready Crop Recommendation
MCDM (Multi-Criteria Decision Making) algoritmi
"""
import numpy as np
import os
import joblib

class CropRecommender:
    def __init__(self, model_path='ai_models/trained/'):
        """MCDM modellarini yuklash"""
        self.model_path = model_path
        self.yield_model = None
        self.profit_model = None
        self.risk_model = None
        
        # Ekinlar ma'lumotlari
        self.crops_data = {
            "bug'doy": {
                "yield_per_ha": 3.5,
                "cost_per_ha": 500000,
                "price_per_ton": 200000,
                "risk": 0.08,
                "harvest_months": 4,
                "soil_preference": ["loam", "clay"]
            },
            "makkajo'xori": {
                "yield_per_ha": 5.2,
                "cost_per_ha": 600000,
                "price_per_ton": 180000,
                "risk": 0.12,
                "harvest_months": 3,
                "soil_preference": ["loam", "silt"]
            },
            "sholi": {
                "yield_per_ha": 4.0,
                "cost_per_ha": 700000,
                "price_per_ton": 250000,
                "risk": 0.10,
                "harvest_months": 5,
                "soil_preference": ["clay", "silt"]
            },
            "paxta": {
                "yield_per_ha": 2.8,
                "cost_per_ha": 800000,
                "price_per_ton": 300000,
                "risk": 0.15,
                "harvest_months": 6,
                "soil_preference": ["loam", "sandy"]
            }
        }
        
        self.load_models()
    
    def load_models(self):
        """Modellarni yuklash"""
        try:
            yield_path = os.path.join(self.model_path, 'crop_yield_model.pkl')
            profit_path = os.path.join(self.model_path, 'crop_profit_model.pkl')
            risk_path = os.path.join(self.model_path, 'crop_risk_model.pkl')
            
            if os.path.exists(yield_path):
                self.yield_model = joblib.load(yield_path)
                print(f"✅ Yield model yuklandi: {yield_path}")
            
            if os.path.exists(profit_path):
                self.profit_model = joblib.load(profit_path)
                print(f"✅ Profit model yuklandi: {profit_path}")
            
            if os.path.exists(risk_path):
                self.risk_model = joblib.load(risk_path)
                print(f"✅ Risk model yuklandi: {risk_path}")
                
        except Exception as e:
            print(f"⚠️ Model yuklashda xato: {e}")
            print("Demo mode ishlatiladi")
    
    def recommend(self, data: dict):
        """
        Ekin tavsiyasi
        
        Args:
            data: {
                'land_area': float,
                'soil_type': str,
                'location': str,
                'budget': float,
                'goal': str  # 'profit', 'low_risk', 'balanced'
            }
        
        Returns:
            dict: Tavsiya qilingan ekin ma'lumotlari
        """
        land_area = data.get('land_area', 10)
        soil_type = data.get('soil_type', 'loam').lower()
        budget = data.get('budget', 5000000)
        goal = data.get('goal', 'balanced')
        
        # Eng yaxshi ekinni tanlash
        best_crop = None
        best_score = -1
        
        for crop_name, crop_data in self.crops_data.items():
            total_cost = crop_data["cost_per_ha"] * land_area
            
            # Byudjet tekshiruvi
            if total_cost > budget:
                continue
            
            expected_yield = crop_data["yield_per_ha"] * land_area
            expected_profit = expected_yield * crop_data["price_per_ton"] - total_cost
            
            # Tuproq mos kelishini tekshirish
            soil_bonus = 1.2 if soil_type in crop_data["soil_preference"] else 1.0
            
            # Maqsadga qarab ball berish
            if goal == "profit":
                score = expected_profit * soil_bonus
            elif goal == "low_risk":
                score = (1 - crop_data["risk"]) * expected_profit * soil_bonus
            else:  # balanced
                score = (expected_profit * 0.7 + (1 - crop_data["risk"]) * 1000000 * 0.3) * soil_bonus
            
            if score > best_score:
                best_score = score
                best_crop = {
                    "recommended_crop": crop_name.capitalize(),
                    "expected_yield": round(expected_yield, 2),
                    "cost": round(total_cost, 2),
                    "profit": round(expected_profit, 2),
                    "risk": crop_data["risk"],
                    "harvest_months": crop_data["harvest_months"]
                }
        
        if best_crop is None:
            return {
                "recommended_crop": "Byudjet yetarli emas",
                "expected_yield": 0,
                "cost": 0,
                "profit": 0,
                "risk": 0,
                "harvest_months": 0
            }
        
        return best_crop
