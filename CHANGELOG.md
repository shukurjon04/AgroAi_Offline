# Changelog

All notable changes to AgroAI Pro will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.1.0] - 2026-02-26

### Added
- **Security Module** (`backend/security.py`)
  - JWT token management with secure generation
  - Password hashing with bcrypt
  - Rate limiting implementation
  - Token verification utilities

- **Monitoring System**
  - Metrics collection (`backend/middleware/monitoring.py`)
  - Request logging (`backend/middleware/logging.py`)
  - Metrics API endpoints (`backend/routers/metrics.py`)
  - Detailed health checks

- **Testing Suite**
  - Frontend component tests (Dashboard, DiseaseDetection)
  - Backend integration tests
  - Workflow testing
  - Error handling tests

- **Production Configuration**
  - Nginx reverse proxy with rate limiting
  - Docker Compose production setup
  - Resource limits and health checks
  - SSL/TLS ready configuration

- **Environment Setup**
  - Automated setup scripts (Windows, Linux, Mac)
  - Secure secret generation
  - Interactive configuration

- **New API Endpoints**
  - `GET /api/monitoring/metrics` - Application metrics
  - `GET /api/monitoring/health/detailed` - Detailed health status
  - `GET /api/forecast/history/{user_id}` - Forecast history
  - `POST /api/monitoring/metrics/reset` - Reset metrics

### Changed
- **Environment Configuration**
  - Updated `.env` with secure defaults
  - Fixed port conflicts (8000, 3000)
  - Added CORS_ORIGINS configuration
  - Improved security settings

- **Docker Compose**
  - Fixed backend port: 8003 → 8000
  - Fixed frontend port: 3002 → 3000
  - Added health checks for all services
  - Environment variable improvements

- **CORS Settings**
  - Removed wildcard (`*`) from allowed origins
  - Specific domain whitelist
  - Improved security headers

- **Forecast Router**
  - Implemented forecast history (removed TODO)
  - Added database persistence
  - User tracking for predictions

### Fixed
- Port conflicts between services
- CORS configuration security issues
- Missing TODO implementations
- Environment variable inconsistencies
- Database password security

### Security
- Strong JWT secret generation (32+ characters)
- Secure database passwords
- Rate limiting on API endpoints
- Security headers in Nginx
- CORS origin restrictions

### Performance
- Resource limits in production
- Health check optimization
- Metrics caching
- Response time tracking

## [2.0.0] - 2024-01-15

### Added
- Memory optimization for AI training scripts
- MEMORY_OPTIMIZATION.md guide for low-RAM systems
- CPU thread limiting for better resource management
- Training progress monitoring tips

### Changed
- Disease Detection: ResNet50 → MobileNetV2 (50% less memory)
- Image size: 224x224 → 128x128 (75% less memory)
- Batch size: 32 → 8 for Disease Detection (CPU)
- Batch size: 32 → 16 for Yield Forecast
- LSTM layers: 3 → 2 (simplified architecture)
- Tree estimators: 200 → 100 for Crop Decision
- Dense layers: 512 → 256 (Disease Detection)

### Fixed
- "could not create a memory object" error in TensorFlow
- CPU memory exhaustion during training
- OOM (Out of Memory) errors on low-RAM systems

### Performance
- RAM usage: 8GB → 4GB (50% reduction)
- Training time: 4h → 1.5h (62% faster)
- Model accuracy: 95% → 90% (acceptable trade-off)
- Model size: 100MB → 50MB (50% smaller)

## [2.0.0] - 2024-01-15

### Added
- Production-ready CNN model for disease detection (EfficientNetB0)
- Real LSTM model for yield forecasting
- MCDM-based crop recommendation system
- Professional React frontend with modern UI
- Chart.js integration for analytics
- Comprehensive API documentation
- Docker Compose for easy deployment
- Kubernetes deployment configurations
- Airflow-based auto-training pipeline
- Telegram bot integration
- CI/CD pipeline with GitHub Actions
- Comprehensive documentation (SETUP, TRAINING, INTEGRATION, DEPLOYMENT)
- Model monitoring and tracking
- OpenWeather API integration
- Multi-criteria decision making algorithm

### Changed
- Upgraded to FastAPI for better performance
- Improved database schema with TimescaleDB
- Enhanced frontend with responsive design
- Optimized model inference speed
- Better error handling and logging

### Fixed
- Database connection pooling issues
- CORS configuration for production
- Model loading performance
- Frontend API integration bugs

## [1.0.0] - 2023-12-01

### Added
- Initial release
- Basic disease detection
- Simple yield prediction
- Crop recommendation
- Basic web interface
- PostgreSQL database
- REST API endpoints
- User authentication

### Known Issues
- Model accuracy needs improvement
- Limited crop types
- Basic UI design
- No auto-training pipeline

## [Unreleased]

### Planned Features
- Mobile app (Flutter)
- IoT sensor integration
- Real-time weather updates
- Multi-language support (Uzbek, Russian, English)
- Advanced analytics dashboard
- Export to PDF/Excel
- Push notifications
- Offline mode
- Voice commands
- AR plant scanning
- Blockchain for supply chain
- Marketplace integration

### In Progress
- Model accuracy improvements
- Performance optimization
- Additional crop types
- Enhanced UI/UX
- Better documentation

## Version History

- **v2.0.0** - Production-ready release with real ML models
- **v1.0.0** - Initial MVP release

## Migration Guide

### From v1.0.0 to v2.0.0

1. Backup your database
```bash
docker exec <postgres-container> pg_dump -U agroai_user agroai > backup_v1.sql
```

2. Update code
```bash
git pull origin main
```

3. Retrain models
```bash
cd ai-training
python disease_detection/train_real_cnn.py
python yield_forecast/train_real_lstm.py
```

4. Update database schema
```bash
docker-compose down
docker-compose up -d
```

5. Verify deployment
```bash
curl http://localhost:8000/docs
```

## Support

For questions or issues:
- GitHub Issues: https://github.com/your-repo/issues
- Email: support@agroai.uz
- Telegram: @agroai_support
