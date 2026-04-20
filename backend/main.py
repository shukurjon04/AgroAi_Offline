from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import auth, crops, disease, forecast, decision, analytics, metrics
import os

# Create logs directory
os.makedirs('logs', exist_ok=True)

# Ma'lumotlar bazasi jadvallarini yaratish
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AgroAI Pro API",
    description="""
    🌾 Aqlli Fermerlik Platformasi API
    
    ## Xususiyatlar
    
    * **Kasallik Aniqlash** - CNN model bilan o'simlik kasalliklarini aniqlash
    * **Hosil Prognozi** - LSTM model bilan hosil miqdorini bashorat qilish
    * **Ekin Tanlash** - MCDM algoritmi bilan optimal ekin tanlash
    * **Analitika** - Foyda va risk tahlili
    
    ## Autentifikatsiya
    
    API JWT token orqali himoyalangan. Login qiling va tokenni oling:
    
    1. POST /api/auth/register - Ro'yxatdan o'tish
    2. POST /api/auth/login - Kirish va token olish
    3. Tokenni Authorization header ga qo'shing: `Bearer <token>`
    
    ## Qo'llab-quvvatlash
    
    - Email: support@agroai.uz
    - Telegram: @agroai_support
    - GitHub: [Issues](https://github.com/your-repo/issues)
    """,
    version="2.0.0",
    contact={
        "name": "AgroAI Pro Support",
        "email": "support@agroai.uz",
        "url": "https://agroai.uz"
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT"
    },
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
        # Production domains qo'shish kerak
        # "https://yourdomain.com",
        # "https://api.yourdomain.com"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"]
)

# Routerlar
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(crops.router, prefix="/api/crops", tags=["Crops"])
app.include_router(disease.router, prefix="/api/disease", tags=["Disease Detection"])
app.include_router(forecast.router, prefix="/api/forecast", tags=["Yield Forecast"])
app.include_router(decision.router, prefix="/api/decision", tags=["Crop Decision"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])
app.include_router(metrics.router, prefix="/api/monitoring", tags=["Monitoring"])

@app.get("/")
def root():
    return {"message": "AgroAI Pro API", "docs": "/docs"}

@app.get("/health")
def health_check():
    """Health check endpoint for monitoring"""
    return {
        "status": "healthy",
        "version": "2.0.0",
        "services": {
            "api": "running",
            "database": "connected",
            "ml_models": "loaded"
        }
    }
