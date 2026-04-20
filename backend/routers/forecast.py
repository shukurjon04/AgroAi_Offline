from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import ForecastRequest, ForecastResponse
from ai_models.yield_predictor_production import YieldPredictor
import numpy as np

router = APIRouter()

# Yield predictor modelini yuklash
try:
    predictor = YieldPredictor()
    print("✅ Yield Predictor model yuklandi")
except Exception as e:
    print(f"⚠️ Yield Predictor model yuklanmadi: {e}")
    predictor = None

@router.post("/predict", response_model=ForecastResponse)
async def predict_yield(request: ForecastRequest, db: Session = Depends(get_db)):
    """
    Hosil miqdorini bashorat qilish
    
    - **crop_id**: Ekin ID
    - **land_area**: Yer maydoni (gektar)
    - **soil_type**: Tuproq turi
    - **location**: Joylashuv
    """
    from models import YieldForecast
    
    try:
        if predictor is None:
            # Demo response
            result = ForecastResponse(
                predicted_yield=round(np.random.uniform(3.5, 6.5), 2),
                cost=round(request.land_area * 500000, 2),
                profit=round(request.land_area * 1200000, 2),
                risk=round(np.random.uniform(0.1, 0.3), 2),
                harvest_time="3-4 oy"
            )
        else:
            # Real prediction
            prediction = predictor.predict(
                crop_id=request.crop_id,
                land_area=request.land_area,
                soil_type=request.soil_type,
                location=request.location
            )
            result = ForecastResponse(**prediction)
        
        # Database ga saqlash (agar user_id mavjud bo'lsa)
        # Note: user_id ni request dan olish kerak (authentication orqali)
        # Hozircha demo user_id = 1
        try:
            forecast_record = YieldForecast(
                crop_id=request.crop_id,
                user_id=1,  # TODO: Get from authentication
                predicted_yield=result.predicted_yield,
                cost=result.cost,
                profit=result.profit,
                risk=result.risk
            )
            db.add(forecast_record)
            db.commit()
        except Exception as db_error:
            print(f"⚠️ Database save error: {db_error}")
            # Continue even if database save fails
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@router.get("/history/{user_id}")
async def get_forecast_history(user_id: int, db: Session = Depends(get_db)):
    """Foydalanuvchining prognoz tarixini olish"""
    from models import YieldForecast, Crop
    from sqlalchemy import desc
    
    try:
        # Database dan foydalanuvchining barcha prognozlarini olish
        forecasts = db.query(YieldForecast).filter(
            YieldForecast.user_id == user_id
        ).order_by(desc(YieldForecast.created_at)).limit(50).all()
        
        # Crop ma'lumotlarini qo'shish
        result = []
        for forecast in forecasts:
            crop = db.query(Crop).filter(Crop.id == forecast.crop_id).first()
            result.append({
                "id": forecast.id,
                "crop_name": crop.name if crop else "Unknown",
                "predicted_yield": forecast.predicted_yield,
                "cost": forecast.cost,
                "profit": forecast.profit,
                "risk": forecast.risk,
                "created_at": forecast.created_at.isoformat()
            })
        
        return {
            "user_id": user_id,
            "total_forecasts": len(result),
            "forecasts": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
