"""
OpenWeather API orqali ob-havo ma'lumotlarini yig'ish
"""
import requests
import pandas as pd
from datetime import datetime, timedelta
import os

API_KEY = os.getenv('OPENWEATHER_API_KEY', 'YOUR_API_KEY')
BASE_URL = 'https://api.openweathermap.org/data/2.5'

def get_current_weather(city):
    """Joriy ob-havo"""
    url = f"{BASE_URL}/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    return response.json()

def get_forecast(city, days=5):
    """5 kunlik prognoz"""
    url = f"{BASE_URL}/forecast?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    return response.json()

def get_historical_weather(lat, lon, start_date, end_date):
    """Tarixiy ob-havo (premium API kerak)"""
    # OpenWeather Historical API
    # Yoki boshqa manba: Visual Crossing Weather API
    pass

def collect_and_save(cities=['Tashkent', 'Samarkand', 'Fergana']):
    """Ob-havo ma'lumotlarini yig'ish va saqlash"""
    weather_data = []
    
    for city in cities:
        print(f"Yig'ilmoqda: {city}")
        data = get_current_weather(city)
        
        if data.get('cod') == 200:
            weather_data.append({
                'city': city,
                'date': datetime.now(),
                'temperature': data['main']['temp'],
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'weather': data['weather'][0]['main'],
                'wind_speed': data['wind']['speed']
            })
    
    # Save to CSV
    df = pd.DataFrame(weather_data)
    df.to_csv('datasets/weather_data.csv', mode='a', header=False, index=False)
    print(f"Saqlandi: {len(weather_data)} yozuv")

if __name__ == '__main__':
    print("Ob-havo ma'lumotlari yig'ilmoqda...")
    collect_and_save()
    print("Tugadi!")
