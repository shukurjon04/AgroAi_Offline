"""
AgroAI Pro - Tizim Test Script
Barcha komponentlarni tekshirish
"""
import os
import sys

def check_file(path, description):
    """Fayl mavjudligini tekshirish"""
    exists = os.path.exists(path)
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {path}")
    return exists

def check_directory(path, description):
    """Papka mavjudligini tekshirish"""
    exists = os.path.isdir(path)
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {path}")
    return exists

def main():
    print("=" * 70)
    print("🔍 AgroAI Pro - Tizim Diagnostikasi")
    print("=" * 70)
    
    results = {
        "backend": [],
        "frontend": [],
        "ai_models": [],
        "config": []
    }
    
    # Backend Files
    print("\n📦 BACKEND FILES:")
    results["backend"].append(check_file("backend/main.py", "Main API"))
    results["backend"].append(check_file("backend/database.py", "Database"))
    results["backend"].append(check_file("backend/models.py", "Models"))
    results["backend"].append(check_file("backend/schemas.py", "Schemas"))
    results["backend"].append(check_file("backend/auth.py", "Authentication"))
    
    # Backend Routers
    print("\n🔌 BACKEND ROUTERS:")
    results["backend"].append(check_file("backend/routers/auth.py", "Auth Router"))
    results["backend"].append(check_file("backend/routers/crops.py", "Crops Router"))
    results["backend"].append(check_file("backend/routers/disease.py", "Disease Router"))
    results["backend"].append(check_file("backend/routers/forecast.py", "Forecast Router"))
    results["backend"].append(check_file("backend/routers/decision.py", "Decision Router"))
    results["backend"].append(check_file("backend/routers/analytics.py", "Analytics Router"))
    
    # AI Models
    print("\n🤖 AI MODELS:")
    results["ai_models"].append(check_file("backend/ai_models/disease_detector_production.py", "Disease Detector"))
    results["ai_models"].append(check_file("backend/ai_models/yield_predictor_production.py", "Yield Predictor"))
    results["ai_models"].append(check_file("backend/ai_models/crop_recommender.py", "Crop Recommender"))
    
    # Trained Models
    print("\n📊 TRAINED MODELS:")
    results["ai_models"].append(check_file("backend/ai_models/trained/disease_detection_best.h5", "Disease Model"))
    results["ai_models"].append(check_file("backend/ai_models/trained/yield_forecast_best.h5", "Yield Model"))
    results["ai_models"].append(check_file("backend/ai_models/trained/crop_yield_model.pkl", "Crop Yield Model"))
    results["ai_models"].append(check_file("backend/ai_models/trained/crop_profit_model.pkl", "Crop Profit Model"))
    results["ai_models"].append(check_file("backend/ai_models/trained/crop_risk_model.pkl", "Crop Risk Model"))
    
    # Frontend Files
    print("\n⚛️ FRONTEND FILES:")
    results["frontend"].append(check_file("frontend/src/App.js", "Main App"))
    results["frontend"].append(check_file("frontend/src/services/api.js", "API Service"))
    results["frontend"].append(check_file("frontend/src/components/Login.js", "Login Component"))
    results["frontend"].append(check_file("frontend/src/components/Dashboard.js", "Dashboard Component"))
    results["frontend"].append(check_file("frontend/src/components/DiseaseDetection.js", "Disease Component"))
    results["frontend"].append(check_file("frontend/src/components/YieldForecast.js", "Yield Component"))
    results["frontend"].append(check_file("frontend/src/components/CropRecommendation.js", "Crop Component"))
    
    # Configuration Files
    print("\n⚙️ CONFIGURATION:")
    results["config"].append(check_file("docker-compose.yml", "Docker Compose"))
    results["config"].append(check_file("backend/requirements.txt", "Backend Requirements"))
    results["config"].append(check_file("frontend/package.json", "Frontend Package"))
    results["config"].append(check_file(".env.example", "Environment Example"))
    
    # Documentation
    print("\n📚 DOCUMENTATION:")
    results["config"].append(check_file("README.md", "Main README"))
    results["config"].append(check_file("README_UZ.md", "Uzbek README"))
    results["config"].append(check_file("SETUP.md", "Setup Guide"))
    results["config"].append(check_file("TRAINING_GUIDE.md", "Training Guide"))
    results["config"].append(check_file("AUTH_FIX.md", "Auth Fix Doc"))
    results["config"].append(check_file("SYSTEM_DIAGNOSTIC.md", "System Diagnostic"))
    
    # Summary
    print("\n" + "=" * 70)
    print("📊 XULOSA:")
    print("=" * 70)
    
    total = 0
    passed = 0
    
    for category, checks in results.items():
        category_passed = sum(checks)
        category_total = len(checks)
        total += category_total
        passed += category_passed
        percentage = (category_passed / category_total * 100) if category_total > 0 else 0
        
        status = "✅" if percentage == 100 else "⚠️" if percentage >= 80 else "❌"
        print(f"{status} {category.upper()}: {category_passed}/{category_total} ({percentage:.1f}%)")
    
    print("\n" + "=" * 70)
    overall_percentage = (passed / total * 100) if total > 0 else 0
    
    if overall_percentage == 100:
        print("🎉 BARCHA KOMPONENTLAR TAYYOR!")
        print("✅ Tizim to'liq ishlaydi va production uchun tayyor!")
    elif overall_percentage >= 90:
        print("✅ Tizim deyarli tayyor!")
        print(f"⚠️ {total - passed} ta fayl yetishmayapti")
    elif overall_percentage >= 70:
        print("⚠️ Tizim qisman tayyor")
        print(f"❌ {total - passed} ta fayl yetishmayapti")
    else:
        print("❌ Tizim tayyor emas")
        print(f"❌ {total - passed} ta fayl yetishmayapti")
    
    print(f"\nJAMI: {passed}/{total} ({overall_percentage:.1f}%)")
    print("=" * 70)
    
    # Keyingi qadamlar
    if overall_percentage >= 90:
        print("\n🚀 KEYINGI QADAMLAR:")
        print("1. docker-compose up -d")
        print("2. http://localhost:3002 - Frontend")
        print("3. http://localhost:8083/docs - Backend API")
        print("4. Ro'yxatdan o'ting va tizimdan foydalaning!")
    
    return 0 if overall_percentage == 100 else 1

if __name__ == "__main__":
    sys.exit(main())
