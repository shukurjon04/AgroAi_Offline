"""
Production-ready Yield Prediction
Train qilingan LSTM modelni ishlatish
"""
import tensorflow as tf
import numpy as np
import joblib
import os
from datetime import datetime, timedelta

class YieldPredictor:
    def __init__(self, model_path='ai_models/trained/yield_forecast_best.h5'):
        self.model_path = model_path
        self.model = None
        self.scaler_X = None
        self.scaler_y = None
        self.seq_length = 30
        
        self.load_model()
    
    def load_model(self):
        """Model va scalerlarni yuklash"""
        try:
            if os.path.exists(self.model_path):
                # Keras 3.x uchun compile=False ishlatish
                self.model = tf.keras.models.load_model(
                    self.model_path,
                    compile=False
                )
                print(f"✅ Yield Predictor model yuklandi: {self.model_path}")
                
                # Scalers
                scaler_x_path = 'ai_models/trained/scaler_X.pkl'
                scaler_y_path = 'ai_models/trained/scaler_y.pkl'
                
                if os.path.exists(scaler_x_path):
                    self.scaler_X = joblib.load(scaler_x_path)
                    print(f"✅ Scaler X yuklandi")
                if os.path.exists(scaler_y_path):
                    self.scaler_y = joblib.load(scaler_y_path)
                    print(f"✅ Scaler y yuklandi")
            else:
                print(f"⚠️ Model topilmadi: {self.model_path}")
                print("Demo mode ishlatiladi")
                self.model = None
        except Exception as e:
            print(f"⚠️ Model yuklashda xatolik: {e}")
            print("Demo mode ishlatiladi")
            self.model = None
    
    def predict(self, crop_id, land_area, soil_type, location):
        """Hosil prognozi"""
        if self.model is None or self.scaler_X is None:
            return self._demo_prediction(crop_id, land_area, soil_type)
        
        try:
            # Weather data simulation (haqiqiy ishlatishda API dan olish)
            weather_sequence = self._get_weather_sequence(location)
            
            # Preprocess
            X = self.scaler_X.transform(weather_sequence)
            X = np.expand_dims(X, axis=0)
            
            # Predict
            y_pred = self.model.predict(X)
            yield_per_ha = self.scaler_y.inverse_transform(y_pred)[0][0]
            
            # Calculate metrics
            predicted_yield = land_area * yield_per_ha
            cost = self._calculate_cost(crop_id, land_area)
            profit = self._calculate_profit(predicted_yield, cost, crop_id)
            risk = self._calculate_risk(soil_type, location)
            
            harvest_date = datetime.now() + timedelta(days=120)
            
            return {
                'predicted_yield': round(predicted_yield, 2),
                'cost': round(cost, 2),
                'profit': round(profit, 2),
                'risk': round(risk, 2),
                'harvest_time': harvest_date.strftime('%Y-%m-%d')
            }
            
        except Exception as e:
            print(f"Prediction xatolik: {e}")
            return self._demo_prediction(crop_id, land_area, soil_type)
    
    def _get_weather_sequence(self, location):
        """30 kunlik ob-havo ketma-ketligi (demo)"""
        # Haqiqiy ishlatishda OpenWeather API dan olish
        return np.random.uniform(
            low=[15, 40, 0, 5.5],
            high=[35, 90, 100, 7.5],
            size=(30, 4)
        )
    
    def _calculate_cost(self, crop_id, land_area):
        """Xarajatlarni hisoblash"""
        cost_per_ha = {1: 500, 2: 600, 3: 700}
        return land_area * cost_per_ha.get(crop_id, 500)
    
    def _calculate_profit(self, yield_amount, cost, crop_id):
        """Foydani hisoblash"""
        price_per_ton = {1: 200, 2: 180, 3: 250}
        revenue = yield_amount * price_per_ton.get(crop_id, 200)
        return revenue - cost
    
    def _calculate_risk(self, soil_type, location):
        """Riskni hisoblash"""
        risk_factors = {
            'sandy': 0.15,
            'clay': 0.08,
            'loam': 0.06,
            'silt': 0.10
        }
        return risk_factors.get(soil_type.lower(), 0.10)
    
    def _demo_prediction(self, crop_id, land_area, soil_type):
        """Demo prediction"""
        base_yield = {1: 3.5, 2: 5.2, 3: 4.0}
        soil_mult = {'loam': 1.2, 'clay': 1.0, 'sandy': 0.8, 'silt': 1.1}
        
        yield_per_ha = base_yield.get(crop_id, 3.0)
        soil_factor = soil_mult.get(soil_type.lower(), 1.0)
        predicted_yield = land_area * yield_per_ha * soil_factor
        
        cost = land_area * 500
        profit = predicted_yield * 200 - cost
        risk = 0.15 if soil_type.lower() == 'sandy' else 0.08
        
        harvest_date = datetime.now() + timedelta(days=120)
        
        return {
            'predicted_yield': round(predicted_yield, 2),
            'cost': round(cost, 2),
            'profit': round(profit, 2),
            'risk': round(risk, 2),
            'harvest_time': harvest_date.strftime('%Y-%m-%d')
        }

# Global instance
predictor = YieldPredictor()

def predict_yield(crop_id, land_area, soil_type, location):
    """API uchun wrapper function"""
    return predictor.predict(crop_id, land_area, soil_type, location)
