#!/bin/bash

echo "============================================================"
echo "  MILLION+ EKINLAR BAZASINI YARATISH"
echo "============================================================"
echo ""

echo "1. Backend containerga tqdm o'rnatish..."
docker-compose exec backend pip install tqdm

echo ""
echo "2. Database migration..."
docker-compose exec backend python -c "from database import Base, engine; Base.metadata.create_all(bind=engine)"

echo ""
echo "3. Million+ ekinlar qo'shish (TEZ USUL)..."
echo "Bu jarayon 1-2 daqiqa davom etadi..."
docker-compose exec backend python seed_crops_fast.py

echo ""
echo "============================================================"
echo "  YAKUNLANDI!"
echo "============================================================"
echo ""
echo "Database ga kirish:"
echo "  docker-compose exec postgres psql -U agroai_user -d agroai"
echo ""
echo "Ekinlar sonini tekshirish:"
echo "  SELECT COUNT(*) FROM crops;"
echo ""
