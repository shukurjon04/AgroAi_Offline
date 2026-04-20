# AgroAI Pro - Production Deployment Guide

## Pre-requisites

- Docker & Docker Compose
- Kubernetes cluster (optional)
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- 8GB+ RAM
- 50GB+ disk space

## Quick Production Deployment

### 1. Clone & Setup

```bash
git clone <repository-url>
cd agroai-pro

# Create environment file
cp .env.example .env

# Edit .env with production values
nano .env
```

### 2. Train AI Models

```bash
# Install dependencies
cd ai-training
pip install -r requirements.txt

# Setup Kaggle API (for datasets)
mkdir -p ~/.kaggle
cp kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json

# Download datasets and train models
cd disease_detection
python download_dataset.py
python train_real_cnn.py

cd ../yield_forecast
python collect_weather_data.py
python train_real_lstm.py

cd ../crop_decision
python train_mcdm.py
```

### 3. Deploy with Docker

```bash
# Build and start all services
docker-compose up -d --build

# Check status
docker-compose ps
docker-compose logs -f
```

### 4. Setup Auto-Train Pipeline

```bash
cd ai-training/auto_train_pipeline

# Start Airflow
docker-compose -f docker-compose.airflow.yml up -d

# Access Airflow UI: http://localhost:8080
# Username: admin
# Password: admin
```

### 5. Verify Deployment

```bash
# Backend API
curl http://localhost:8000/docs

# Frontend
open http://localhost:3000

# Database
docker exec -it <postgres-container> psql -U agroai_user -d agroai
```

## Kubernetes Deployment

### 1. Build Docker Images

```bash
# Backend
cd backend
docker build -t agroai-backend:latest .

# Frontend
cd ../frontend
docker build -t agroai-frontend:latest .

# Push to registry
docker tag agroai-backend:latest your-registry/agroai-backend:latest
docker push your-registry/agroai-backend:latest

docker tag agroai-frontend:latest your-registry/agroai-frontend:latest
docker push your-registry/agroai-frontend:latest
```

### 2. Create Secrets

```bash
cd kubernetes

# Copy and edit secrets
cp secrets.example.yaml secrets.yaml
nano secrets.yaml

# Apply secrets
kubectl apply -f secrets.yaml
```

### 3. Deploy to Kubernetes

```bash
# Apply deployment
kubectl apply -f deployment.yaml

# Check status
kubectl get pods
kubectl get services

# Get external IPs
kubectl get svc agroai-backend-service
kubectl get svc agroai-frontend-service
```

### 4. Scale Services

```bash
# Scale backend
kubectl scale deployment agroai-backend --replicas=5

# Scale frontend
kubectl scale deployment agroai-frontend --replicas=3
```

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://user:pass@host:5432/agroai
JWT_SECRET=your-secret-key-min-32-chars
OPENWEATHER_API_KEY=your_api_key
```

### Frontend (.env)
```env
REACT_APP_API_URL=https://api.yourdomain.com
```

### Telegram Bot (.env)
```env
BOT_TOKEN=your_telegram_bot_token
API_URL=https://api.yourdomain.com
```

## Database Setup

### Initial Migration

```bash
# Connect to database
docker exec -it <postgres-container> psql -U agroai_user -d agroai

# Create tables (automatic on first run)
# Or manually:
python -c "from backend.database import engine, Base; Base.metadata.create_all(bind=engine)"
```

### Backup & Restore

```bash
# Backup
docker exec <postgres-container> pg_dump -U agroai_user agroai > backup.sql

# Restore
docker exec -i <postgres-container> psql -U agroai_user agroai < backup.sql
```

## SSL/TLS Setup

### Using Let's Encrypt

```bash
# Install certbot
sudo apt install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d yourdomain.com -d api.yourdomain.com

# Auto-renewal
sudo certbot renew --dry-run
```

### Nginx Configuration

```nginx
server {
    listen 443 ssl;
    server_name api.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}

server {
    listen 443 ssl;
    server_name yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Monitoring & Logging

### Docker Logs

```bash
# View logs
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres

# Save logs
docker-compose logs > logs.txt
```

### Kubernetes Logs

```bash
# View pod logs
kubectl logs -f <pod-name>

# View all backend logs
kubectl logs -l app=agroai-backend

# Stream logs
kubectl logs -f deployment/agroai-backend
```

### Health Checks

```bash
# Backend health
curl http://localhost:8000/

# Database connection
docker exec <postgres-container> pg_isready -U agroai_user
```

## Performance Optimization

### Backend

1. Enable caching
2. Use connection pooling
3. Optimize database queries
4. Enable gzip compression

### Frontend

1. Build for production: `npm run build`
2. Enable CDN for static assets
3. Implement lazy loading
4. Use service workers

### Database

1. Create indexes
2. Regular VACUUM
3. Connection pooling
4. Read replicas

## Security Checklist

- [ ] Change default passwords
- [ ] Use strong JWT secret (min 32 chars)
- [ ] Enable HTTPS/SSL
- [ ] Configure CORS properly
- [ ] Use environment variables for secrets
- [ ] Enable database encryption
- [ ] Regular security updates
- [ ] Implement rate limiting
- [ ] Use firewall rules
- [ ] Regular backups

## Troubleshooting

### Backend not starting

```bash
# Check logs
docker-compose logs backend

# Check database connection
docker exec <postgres-container> psql -U agroai_user -d agroai

# Restart service
docker-compose restart backend
```

### Frontend not loading

```bash
# Check API URL
echo $REACT_APP_API_URL

# Rebuild
docker-compose up -d --build frontend

# Check CORS settings
```

### Database connection error

```bash
# Check if postgres is running
docker-compose ps postgres

# Check connection string
echo $DATABASE_URL

# Test connection
docker exec <postgres-container> psql -U agroai_user -d agroai -c "SELECT 1"
```

### Models not loading

```bash
# Check if models exist
ls -lh backend/ai_models/trained/

# Retrain models
cd ai-training
python disease_detection/train_real_cnn.py
python yield_forecast/train_real_lstm.py
```

## Maintenance

### Regular Tasks

1. **Daily**: Check logs, monitor performance
2. **Weekly**: Database backup, security updates
3. **Monthly**: Model retraining, performance review
4. **Quarterly**: Security audit, capacity planning

### Model Updates

```bash
# Automatic (via Airflow)
# Schedule: Every Sunday at 3:00 AM

# Manual
cd ai-training
python disease_detection/train_real_cnn.py
python yield_forecast/train_real_lstm.py
python crop_decision/train_mcdm.py

# Copy to backend
cp models/*.h5 ../backend/ai_models/trained/
cp models/*.pkl ../backend/ai_models/trained/
```

## Scaling Strategy

### Horizontal Scaling

```bash
# Docker Compose
docker-compose up -d --scale backend=3

# Kubernetes
kubectl scale deployment agroai-backend --replicas=5
```

### Vertical Scaling

Update resource limits in docker-compose.yml or kubernetes/deployment.yaml

### Load Balancing

Use Nginx or cloud load balancer:
- Round-robin
- Least connections
- IP hash

## Cost Optimization

1. Use spot instances for training
2. Implement auto-scaling
3. Optimize database queries
4. Use CDN for static assets
5. Compress images and models
6. Cache frequently accessed data

## Support & Resources

- Documentation: [SETUP.md](SETUP.md)
- Training Guide: [TRAINING_GUIDE.md](TRAINING_GUIDE.md)
- Integration: [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)
- Issues: GitHub Issues
- Email: support@agroai.uz
- Telegram: @agroai_support

## License

MIT License - See LICENSE file for details
