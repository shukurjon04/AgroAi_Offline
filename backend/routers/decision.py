from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import DecisionRequest, DecisionResponse
from ai_models.crop_recommender import CropRecommender
import numpy as np

router = APIRouter()

# Crop recommender modelini yuklash
try:
    recommender = CropRecommender()
    print("✅ Crop Recommender model yuklandi")
except Exception as e:
    print(f"⚠️ Crop Recommender model yuklanmadi: {e}")
    print("Demo mode ishlatiladi")
    recommender = None

@router.post("/recommend", response_model=DecisionResponse)
async def recommend_crop(request: DecisionRequest, db: Session = Depends(get_db)):
    """
    Optimal ekin tanlash (MCDM algoritmi)
    
    - **land_area**: Yer maydoni (gektar)
    - **soil_type**: Tuproq turi (loam, clay, sandy, silt)
    - **location**: Joylashuv
    - **budget**: Byudjet (som)
    - **goal**: Maqsad (profit, low_risk, balanced)
    """
    try:
        if recommender is None:
            # Demo response
            crops = ['Bugdoy', 'Makkajoxori', 'Guruch', 'Paxta']
            return DecisionResponse(
                recommended_crop=np.random.choice(crops),
                expected_yield=round(np.random.uniform(4.0, 7.0), 2),
                cost=round(request.land_area * 600000, 2),
                profit=round(request.land_area * 1500000, 2),
                risk=round(np.random.uniform(0.1, 0.25), 2),
                harvest_months=np.random.randint(3, 6)
            )
        
        # Real recommendation
        recommendation = recommender.recommend({
            'land_area': request.land_area,
            'soil_type': request.soil_type,
            'location': request.location,
            'budget': request.budget,
            'goal': request.goal
        })
        
        return DecisionResponse(**recommendation)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation error: {str(e)}")

@router.get("/compare")
async def compare_crops(
    crop1: str,
    crop2: str,
    land_area: float,
    db: Session = Depends(get_db)
):
    """Ikki ekinni solishtirish"""
    return {
        "crop1": {
            "name": crop1,
            "yield": round(np.random.uniform(4.0, 6.0), 2),
            "profit": round(land_area * 1200000, 2),
            "risk": round(np.random.uniform(0.1, 0.2), 2)
        },
        "crop2": {
            "name": crop2,
            "yield": round(np.random.uniform(4.0, 6.0), 2),
            "profit": round(land_area * 1300000, 2),
            "risk": round(np.random.uniform(0.15, 0.25), 2)
        },
        "recommendation": crop1 if np.random.random() > 0.5 else crop2
    }
