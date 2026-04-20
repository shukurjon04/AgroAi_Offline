#!/usr/bin/env python3
"""
Environment Setup Script
Generates secure environment variables
"""
import secrets
import os
from pathlib import Path

def generate_jwt_secret(length=32):
    """Generate secure JWT secret"""
    return secrets.token_urlsafe(length)

def generate_db_password(length=24):
    """Generate secure database password"""
    chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*'
    return ''.join(secrets.choice(chars) for _ in range(length))

def setup_env():
    """Setup .env file with secure values"""
    print("=" * 60)
    print("AgroAI Pro - Environment Setup")
    print("=" * 60)
    
    # Check if .env exists
    env_path = Path('.env')
    if env_path.exists():
        response = input("\n.env file already exists. Overwrite? (y/N): ")
        if response.lower() != 'y':
            print("Setup cancelled.")
            return
    
    # Generate secure values
    jwt_secret = generate_jwt_secret(32)
    db_password = generate_db_password(24)
    
    print("\n✅ Generated secure values:")
    print(f"   JWT Secret: {jwt_secret[:20]}...")
    print(f"   DB Password: {db_password[:10]}...")
    
    # Get optional values
    print("\n📝 Optional Configuration:")
    bot_token = input("   Telegram Bot Token (press Enter to skip): ").strip()
    weather_api_key = input("   OpenWeather API Key (press Enter to skip): ").strip()
    
    # Create .env content
    env_content = f"""# Database
DATABASE_URL=postgresql://agroai_user:{db_password}@postgres:5432/agroai

# JWT Secret (Auto-generated)
JWT_SECRET={jwt_secret}

# Telegram Bot
BOT_TOKEN={bot_token if bot_token else 'YOUR_TELEGRAM_BOT_TOKEN_HERE'}

# API URLs
API_URL=http://backend:8000
REACT_APP_API_URL=http://localhost:8000

# OpenWeather API (optional)
OPENWEATHER_API_KEY={weather_api_key if weather_api_key else 'your_openweather_api_key_here'}

# Security
CORS_ORIGINS=http://localhost:3000,http://localhost:8000,http://127.0.0.1:3000,http://127.0.0.1:8000
"""
    
    # Write to file
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("\n✅ .env file created successfully!")
    print("\n📋 Next steps:")
    print("   1. Review .env file")
    if not bot_token:
        print("   2. Get Telegram Bot Token from @BotFather")
    if not weather_api_key:
        print("   3. Get OpenWeather API key from https://openweathermap.org/api")
    print("   4. Run: docker-compose up -d")
    print("\n" + "=" * 60)

if __name__ == "__main__":
    try:
        setup_env()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
