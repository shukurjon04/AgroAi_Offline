from fastapi import APIRouter, Depends, UploadFile, File
from schemas import DiseaseDetectionResponse
import base64
from ai_models.disease_detector_production import detect_disease

router = APIRouter()

@router.post("/detect", response_model=DiseaseDetectionResponse)
async def detect_crop_disease(file: UploadFile = File(...)):
    """Rasm yuklash orqali kasallik aniqlash"""
    image_data = await file.read()
    image_base64 = base64.b64encode(image_data).decode()
    
    # AI model chaqirish
    result = detect_disease(image_base64)
    
    return DiseaseDetectionResponse(
        disease_name=result["disease"],
        confidence=result["confidence"],
        severity=result["severity"],
        treatment=result["treatment"]
    )
