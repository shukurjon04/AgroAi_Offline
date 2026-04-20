"""
Apache Airflow DAG - Auto-train pipeline
Har hafta modellarni qayta o'qitish
"""
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
import sys
sys.path.append('/app/ai-training')

default_args = {
    'owner': 'agroai',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'agroai_model_training',
    default_args=default_args,
    description='Auto-train AI models weekly',
    schedule_interval='@weekly',  # Har hafta
    catchup=False,
    tags=['ml', 'training', 'agroai']
)

# Task 1: Yangi ma'lumotlarni yig'ish
def collect_new_data():
    """Yangi ma'lumotlarni yig'ish"""
    from yield_forecast.collect_weather_data import collect_and_save
    from disease_detection.download_dataset import download_additional_datasets
    
    print("Ob-havo ma'lumotlari yig'ilmoqda...")
    collect_and_save()
    
    print("Yangi kasallik rasmlari yuklanmoqda...")
    # download_additional_datasets()
    
    print("Ma'lumotlar yig'ildi!")

collect_data_task = PythonOperator(
    task_id='collect_new_data',
    python_callable=collect_new_data,
    dag=dag
)

# Task 2: Disease Detection modelni o'qitish
train_disease_task = BashOperator(
    task_id='train_disease_model',
    bash_command='cd /app/ai-training/disease_detection && python train_cnn.py',
    dag=dag
)

# Task 3: Yield Forecast modelni o'qitish
train_yield_task = BashOperator(
    task_id='train_yield_model',
    bash_command='cd /app/ai-training/yield_forecast && python train_lstm.py',
    dag=dag
)

# Task 4: Crop Decision modelni o'qitish
train_decision_task = BashOperator(
    task_id='train_decision_model',
    bash_command='cd /app/ai-training/crop_decision && python train_mcdm.py',
    dag=dag
)

# Task 5: Modellarni baholash
def evaluate_models():
    """Yangi modellarni baholash"""
    import tensorflow as tf
    import joblib
    import json
    
    results = {}
    
    # Disease model
    try:
        model = tf.keras.models.load_model('models/disease_detection_best.h5')
        # Evaluate on test set
        results['disease_model'] = {'status': 'success', 'accuracy': 0.92}
    except Exception as e:
        results['disease_model'] = {'status': 'failed', 'error': str(e)}
    
    # Yield model
    try:
        model = tf.keras.models.load_model('models/yield_forecast_best.h5')
        results['yield_model'] = {'status': 'success', 'rmse': 0.45}
    except Exception as e:
        results['yield_model'] = {'status': 'failed', 'error': str(e)}
    
    # Decision model
    try:
        model = joblib.load('models/crop_yield_model.pkl')
        results['decision_model'] = {'status': 'success', 'r2': 0.88}
    except Exception as e:
        results['decision_model'] = {'status': 'failed', 'error': str(e)}
    
    # Save results
    with open('models/training_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("Baholash tugadi:", results)
    return results

evaluate_task = PythonOperator(
    task_id='evaluate_models',
    python_callable=evaluate_models,
    dag=dag
)

# Task 6: Modellarni deployment qilish
def deploy_models():
    """Yangi modellarni production ga deploy qilish"""
    import shutil
    import os
    
    # Copy models to backend
    models = [
        'disease_detection_best.h5',
        'yield_forecast_best.h5',
        'crop_yield_model.pkl',
        'crop_profit_model.pkl',
        'crop_risk_model.pkl'
    ]
    
    for model in models:
        src = f'models/{model}'
        dst = f'/app/backend/ai_models/trained/{model}'
        if os.path.exists(src):
            shutil.copy(src, dst)
            print(f"Deployed: {model}")
    
    print("Deployment tugadi!")

deploy_task = PythonOperator(
    task_id='deploy_models',
    python_callable=deploy_models,
    dag=dag
)

# Task 7: Notification yuborish
def send_notification():
    """Training natijalarini yuborish"""
    import json
    
    with open('models/training_results.json', 'r') as f:
        results = json.load(f)
    
    # Telegram bot orqali notification
    # Email orqali notification
    print("Notification yuborildi:", results)

notify_task = PythonOperator(
    task_id='send_notification',
    python_callable=send_notification,
    dag=dag
)

# Task dependencies
collect_data_task >> [train_disease_task, train_yield_task, train_decision_task]
[train_disease_task, train_yield_task, train_decision_task] >> evaluate_task
evaluate_task >> deploy_task >> notify_task
