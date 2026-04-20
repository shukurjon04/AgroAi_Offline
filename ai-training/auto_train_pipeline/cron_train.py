"""
Oddiy cron job yordamida auto-train
Airflow o'rnatilmagan bo'lsa, bu ishlatiladi
"""
import schedule
import time
import subprocess
import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/auto_train.log'),
        logging.StreamHandler()
    ]
)

def run_training_pipeline():
    """Training pipeline ni ishga tushirish"""
    logging.info("=" * 50)
    logging.info("Auto-train pipeline boshlandi")
    
    try:
        # 1. Ma'lumotlar yig'ish
        logging.info("1. Ma'lumotlar yig'ilmoqda...")
        subprocess.run(['python', 'yield_forecast/collect_weather_data.py'], check=True)
        
        # 2. Disease model
        logging.info("2. Disease detection model o'qitilmoqda...")
        subprocess.run(['python', 'disease_detection/train_cnn.py'], check=True)
        
        # 3. Yield model
        logging.info("3. Yield forecast model o'qitilmoqda...")
        subprocess.run(['python', 'yield_forecast/train_lstm.py'], check=True)
        
        # 4. Decision model
        logging.info("4. Crop decision model o'qitilmoqda...")
        subprocess.run(['python', 'crop_decision/train_mcdm.py'], check=True)
        
        logging.info("Training muvaffaqiyatli tugadi!")
        
    except Exception as e:
        logging.error(f"Xatolik: {str(e)}")

def daily_data_collection():
    """Har kuni ob-havo ma'lumotlarini yig'ish"""
    logging.info("Kunlik ma'lumotlar yig'ilmoqda...")
    try:
        subprocess.run(['python', 'yield_forecast/collect_weather_data.py'], check=True)
        logging.info("Kunlik ma'lumotlar yig'ildi!")
    except Exception as e:
        logging.error(f"Xatolik: {str(e)}")

# Schedule
schedule.every().day.at("02:00").do(daily_data_collection)  # Har kuni soat 2 da
schedule.every().sunday.at("03:00").do(run_training_pipeline)  # Har yakshanba soat 3 da

if __name__ == '__main__':
    logging.info("Cron scheduler ishga tushdi")
    logging.info("Kunlik: 02:00 - Ma'lumotlar yig'ish")
    logging.info("Haftalik: Yakshanba 03:00 - Model training")
    
    while True:
        schedule.run_pending()
        time.sleep(60)  # Har daqiqada tekshirish
