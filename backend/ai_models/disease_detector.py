import base64
import numpy as np
from PIL import Image
from io import BytesIO

# CNN model (haqiqiy modelni train qilish kerak)
def detect_disease(image_base64: str):
    """
    Kasallik aniqlash AI modeli
    Haqiqiy ishlatishda TensorFlow/PyTorch CNN modelini yuklash kerak
    """
    # Demo natija
    diseases = {
        "healthy": {"severity": "none", "treatment": "Ekin sog'lom"},
        "leaf_blight": {"severity": "medium", "treatment": "Fungitsid ishlatish tavsiya etiladi"},
        "rust": {"severity": "high", "treatment": "Darhol davolash kerak, kasallangan barglarni olib tashlang"}
    }
    
    # Oddiy simulyatsiya (haqiqiy modelda CNN prediction bo'ladi)
    detected = "leaf_blight"
    confidence = 0.87
    
    return {
        "disease": detected,
        "confidence": confidence,
        "severity": diseases[detected]["severity"],
        "treatment": diseases[detected]["treatment"]
    }

# Haqiqiy model uchun:
# model = tf.keras.models.load_model('disease_model.h5')
# prediction = model.predict(processed_image)
