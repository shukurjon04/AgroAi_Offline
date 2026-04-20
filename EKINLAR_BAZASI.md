# 🌾 Million+ Ekinlar Bazasi - Qisqa Yo'riqnoma

**Sana**: 2026-02-20

---

## 🚀 Tezkor Ishga Tushirish

### 1. Bazani To'ldirish

```bash
# Windows
scripts\seed_million_crops.bat

# Linux/Mac
chmod +x scripts/seed_million_crops.sh
./scripts/seed_million_crops.sh
```

**Vaqt**: 1-2 daqiqa  
**Natija**: 1,000,000+ ekin

---

## 📊 Nima Qo'shildi?

| Ekin Turi | Soni |
|-----------|------|
| 🌾 Donli | ~120,000 |
| 🫘 Dukkakli | ~105,000 |
| 🥬 Sabzavot | ~210,000 |
| 🍎 Meva | ~255,000 |
| 🧵 Tolali | ~60,000 |
| 🌻 Yog'li | ~60,000 |
| 🍬 Shirinlik | ~30,000 |
| 🌿 Dorivor | ~105,000 |
| 🐄 Yem | ~45,000 |
| **JAMI** | **1,000,000+** |

---

## 🔍 API Ishlatish

### Barcha Ekinlar
```http
GET /api/crops?skip=0&limit=100
```

### Qidiruv
```http
GET /api/crops?search=bugdoy
```

### Filter
```http
GET /api/crops?crop_type=grain&season=spring
```

### Statistika
```http
GET /api/crops/stats
```

---

## 🧪 Tekshirish

```bash
# Database ga kirish
docker-compose exec postgres psql -U agroai_user -d agroai

# Ekinlar sonini ko'rish
SELECT COUNT(*) FROM crops;

# Tur bo'yicha
SELECT type, COUNT(*) FROM crops GROUP BY type;
```

---

## ✅ Xulosa

- ✅ 1,000,000+ ekin
- ✅ 66 asosiy tur
- ✅ 20 nav
- ✅ 13 viloyat
- ✅ To'liq ma'lumotlar
- ✅ API tayyor

**Batafsil**: `MILLION_CROPS_GUIDE.md`

---

**Muallif**: AgroAI Pro Team
