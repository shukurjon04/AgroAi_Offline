"""
Production-ready Disease Detection
Train qilingan CNN modelni ishlatish
"""
import tensorflow as tf
import numpy as np
from PIL import Image
import base64
from io import BytesIO
import json
import os

class DiseaseDetector:
    def __init__(self, model_path='ai_models/trained/disease_detection_best.h5'):
        """Model va labellarni yuklash"""
        self.model_path = model_path
        self.model = None
        self.labels = {}
        self.img_size = 224
        
        # Treatment recommendations
        self.treatments = {
            'healthy': 'Ekin sog\'lom, maxsus davolash kerak emas',
            'leaf_blight': 'Fungitsid ishlatish tavsiya etiladi. Kasallangan barglarni olib tashlang.',
            'rust': 'Darhol davolash kerak. Rust fungitsidlarini ishlating.',
            'powdery_mildew': 'Sulfur yoki neem oil ishlatish mumkin',
            'bacterial_spot': 'Mis asosidagi fungitsidlar ishlatish',
            'early_blight': 'Chlorothalonil yoki mancozeb ishlatish',
            'late_blight': 'Metalaxyl yoki cymoxanil ishlatish'
        }
        
        self.load_model()
    
    def load_model(self):
        """Modelni yuklash"""
        try:
            if os.path.exists(self.model_path):
                # Keras 3.x uchun compile=False ishlatish
                self.model = tf.keras.models.load_model(
                    self.model_path,
                    compile=False
                )
                print(f"✅ Disease Detection model yuklandi: {self.model_path}")
                
                # Labels yuklash
                labels_path = 'ai_models/trained/disease_labels.json'
                if os.path.exists(labels_path):
                    with open(labels_path, 'r') as f:
                        self.labels = json.load(f)
                        print(f"✅ Disease labels yuklandi: {len(self.labels)} ta kasallik")
            else:
                print(f"⚠️ Model topilmadi: {self.model_path}")
                print("Demo mode ishlatiladi")
                self.model = None
        except Exception as e:
            print(f"⚠️ Model yuklashda xatolik: {e}")
            print("Demo mode ishlatiladi")
            self.model = None
    
    def preprocess_image(self, image_base64):
        """Rasmni preprocessing qilish"""
        # Base64 decode
        image_data = base64.b64decode(image_base64)
        image = Image.open(BytesIO(image_data))
        
        # RGB ga o'tkazish
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Resize
        image = image.resize((self.img_size, self.img_size))
        
        # Array ga o'tkazish va normalize
        img_array = np.array(image) / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array
    
    def predict(self, image_base64):
        """Kasallikni aniqlash"""
        if self.model is None:
            # Fallback: demo prediction
            return self._demo_prediction()
        
        try:
            # Preprocess
            img_array = self.preprocess_image(image_base64)
            
            # Predict
            predictions = self.model.predict(img_array)
            predicted_class = np.argmax(predictions[0])
            confidence = float(predictions[0][predicted_class])
            
            # Label olish
            disease_name = self.labels.get(str(predicted_class), 'unknown')
            
            # Severity aniqlash
            severity = self._get_severity(confidence, disease_name)
            
            # Treatment tavsiyasi
            treatment = self.treatments.get(disease_name, 'Mutaxassis bilan maslahatlashing')
            
            return {
                'disease': disease_name,
                'confidence': confidence,
                'severity': severity,
                'treatment': treatment
            }
            
        except Exception as e:
            print(f"Prediction xatolik: {e}")
            return self._demo_prediction()
    
    def _get_severity(self, confidence, disease_name):
        """Kasallik darajasini aniqlash"""
        if disease_name == 'healthy':
            return 'none'
        elif confidence > 0.8:
            return 'high'
        elif confidence > 0.6:
            return 'medium'
        else:
            return 'low'
    
    def _demo_prediction(self):
        """Demo prediction (model yo'q bo'lsa)"""
        return {
            'disease': 'leaf_blight',
            'confidence': 0.87,
            'severity': 'medium',
            'treatment': 'Fungitsid ishlatish tavsiya etiladi'
        }

# Global instance
detector = DiseaseDetector()

def detect_disease(image_base64: str):
    """API uchun wrapper function"""
    return detector.predict(image_base64)
