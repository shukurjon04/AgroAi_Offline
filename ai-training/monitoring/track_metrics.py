"""
Model training metrics ni kuzatish va saqlash
"""
import json
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt

class TrainingMonitor:
    def __init__(self, log_file='logs/training_history.json'):
        self.log_file = log_file
        self.history = self.load_history()
    
    def load_history(self):
        """Tarixni yuklash"""
        try:
            with open(self.log_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    
    def log_training(self, model_name, metrics):
        """Training natijalarini saqlash"""
        entry = {
            'timestamp': datetime.now().isoformat(),
            'model': model_name,
            'metrics': metrics
        }
        self.history.append(entry)
        
        with open(self.log_file, 'w') as f:
            json.dump(self.history, f, indent=2)
    
    def get_model_history(self, model_name):
        """Bitta model tarixini olish"""
        return [h for h in self.history if h['model'] == model_name]
    
    def plot_metrics(self, model_name, metric='accuracy'):
        """Metrikalarni grafik ko'rsatish"""
        history = self.get_model_history(model_name)
        
        if not history:
            print(f"No history for {model_name}")
            return
        
        timestamps = [h['timestamp'] for h in history]
        values = [h['metrics'].get(metric, 0) for h in history]
        
        plt.figure(figsize=(10, 6))
        plt.plot(timestamps, values, marker='o')
        plt.title(f'{model_name} - {metric} over time')
        plt.xlabel('Training Date')
        plt.ylabel(metric)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(f'logs/{model_name}_{metric}.png')
        plt.close()
    
    def compare_models(self):
        """Barcha modellarni taqqoslash"""
        df = pd.DataFrame(self.history)
        print("\n=== Model Performance Comparison ===")
        print(df.groupby('model').last())

# Foydalanish
if __name__ == '__main__':
    monitor = TrainingMonitor()
    
    # Demo log
    monitor.log_training('disease_detection', {
        'accuracy': 0.92,
        'precision': 0.91,
        'recall': 0.93,
        'f1_score': 0.92
    })
    
    monitor.log_training('yield_forecast', {
        'mae': 0.45,
        'rmse': 0.62,
        'r2': 0.88
    })
    
    # Grafik
    monitor.plot_metrics('disease_detection', 'accuracy')
    monitor.compare_models()
