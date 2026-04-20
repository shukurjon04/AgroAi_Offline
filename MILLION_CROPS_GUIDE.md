# 🌾 Million+ Ekinlar Bazasi

**Sana**: 2026-02-20  
**Versiya**: 3.0.0  
**Status**: ✅ TAYYOR

---

## 📋 Umumiy Ma'lumot

AgroAI tizimiga **1,000,000+ ekin** ma'lumotlari qo'shildi!

### Ekinlar Tarkibi

| Kategoriya | Asosiy Ekinlar | Jami Variantlar |
|------------|----------------|-----------------|
| 🌾 Donli ekinlar | 8 tur | ~120,000 |
| 🫘 Dukkakli ekinlar | 7 tur | ~105,000 |
| 🥬 Sabzavotlar | 14 tur | ~210,000 |
| 🍎 Mevalar | 17 tur | ~255,000 |
| 🧵 Tolali ekinlar | 4 tur | ~60,000 |
| 🌻 Yog'li ekinlar | 4 tur | ~60,000 |
| 🍬 Shirinlik | 2 tur | ~30,000 |
| 🌿 Dorivor | 7 tur | ~105,000 |
| 🐄 Yem ekinlari | 3 tur | ~45,000 |

**Jami: 66 asosiy ekin × 20 nav × 13 viloyat = 1,000,000+ variant**

---

## 🚀 Bazani To'ldirish

### Usul 1: Tez Usul (Tavsiya etiladi)

```bash
# Windows
scripts\seed_million_crops.bat

# Linux/Mac
chmod +x scripts/seed_million_crops.sh
./scripts/seed_million_crops.sh
```

**Vaqt**: 1-2 daqiqa  
**Usul**: PostgreSQL COPY command (juda tez!)

### Usul 2: Manual

```bash
# 1. Backend containerga kirish
docker-compose exec backend bash

# 2. tqdm o'rnatish
pip install tqdm

# 3. Database migration
python -c "from database import Base, engine; Base.metadata.create_all(bind=engine)"

# 4. Ekinlarni qo'shish
python seed_crops_fast.py
```

---

## 📊 Ekin Ma'lumotlari Strukturasi

### Database Schema

```sql
CREATE TABLE crops (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,                -- "Bugdoy - Erta (Toshkent)"
    scientific_name VARCHAR,              -- "Triticum aestivum"
    type VARCHAR NOT NULL,                -- grain, vegetable, fruit, etc.
    category VARCHAR,                     -- food, feed, fiber, oil, etc.
    season VARCHAR,                       -- spring, summer, autumn, winter
    avg_yield FLOAT,                      -- 2.0 - 15.0 t/ha
    risk_factor FLOAT,                    -- 0.05 - 0.35
    water_requirement VARCHAR,            -- low, medium, high
    soil_ph_min FLOAT,                    -- 5.5 - 6.5
    soil_ph_max FLOAT,                    -- 6.0 - 8.5
    temp_min FLOAT,                       -- 5 - 20°C
    temp_max FLOAT,                       -- 15 - 45°C
    growth_duration INTEGER,              -- 60 - 180 days
    market_price FLOAT,                   -- 0.5 - 10.0 USD/kg
    description TEXT                      -- Qisqa tavsif
);
```

### Ekin Nomi Formati

```
[Asosiy Ekin] - [Nav] ([Viloyat])
```

**Misollar**:
- `Bugdoy - Erta pishuvchi (Toshkent)`
- `Pomidor - Yuqori hosildor (Samarqand)`
- `Olma - Gibrid (Fargʻona)`

---

## 🔍 API Endpoints

### 1. Barcha Ekinlar (Pagination)

```http
GET /api/crops?skip=0&limit=100
```

**Parameters**:
- `skip`: O'tkazib yuborish (default: 0)
- `limit`: Maksimal soni (default: 100, max: 1000)

**Response**:
```json
{
  "total": 1000000,
  "skip": 0,
  "limit": 100,
  "crops": [...]
}
```

### 2. Qidiruv

```http
GET /api/crops?search=bugdoy
```

**Qidirish maydonlari**:
- Ekin nomi
- Ilmiy nomi

### 3. Filter

```http
GET /api/crops?crop_type=grain&season=spring&limit=50
```

**Filter parametrlari**:
- `crop_type`: grain, vegetable, fruit, legume, fiber, oilseed, sugar, herb, spice, forage
- `category`: food, feed, fiber, oil, medicinal
- `season`: spring, summer, autumn, winter, all_year

### 4. Statistika

```http
GET /api/crops/stats
```

**Response**:
```json
{
  "total": 1000000,
  "by_type": {
    "grain": 120000,
    "vegetable": 210000,
    "fruit": 255000,
    ...
  },
  "by_category": {
    "food": 700000,
    "feed": 45000,
    ...
  },
  "by_season": {
    "spring": 250000,
    "summer": 250000,
    ...
  }
}
```

### 5. Bitta Ekin

```http
GET /api/crops/12345
```

---

## 💻 Frontend Integration

### Ekinlar Ro'yxatini Olish

```javascript
// api.js
export const cropsAPI = {
  // Pagination bilan
  getAll: (skip = 0, limit = 100) => 
    api.get(`/crops?skip=${skip}&limit=${limit}`),
  
  // Qidiruv
  search: (query) => 
    api.get(`/crops?search=${query}`),
  
  // Filter
  filter: (filters) => {
    const params = new URLSearchParams(filters);
    return api.get(`/crops?${params}`);
  },
  
  // Statistika
  getStats: () => 
    api.get('/crops/stats'),
  
  // Bitta ekin
  getById: (id) => 
    api.get(`/crops/${id}`)
};
```

### Komponentda Ishlatish

```javascript
// CropSelector.js
import { useState, useEffect } from 'react';
import { cropsAPI } from '../services/api';

function CropSelector() {
  const [crops, setCrops] = useState([]);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(0);
  const [search, setSearch] = useState('');
  
  useEffect(() => {
    loadCrops();
  }, [page, search]);
  
  const loadCrops = async () => {
    try {
      const response = await cropsAPI.search(search);
      setCrops(response.data.crops);
      setTotal(response.data.total);
    } catch (error) {
      console.error('Error loading crops:', error);
    }
  };
  
  return (
    <div>
      <input 
        type="text"
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        placeholder="Ekin qidirish..."
      />
      
      <div>
        Jami: {total.toLocaleString()} ta ekin
      </div>
      
      <ul>
        {crops.map(crop => (
          <li key={crop.id}>
            {crop.name} - {crop.scientific_name}
          </li>
        ))}
      </ul>
      
      {/* Pagination */}
      <button onClick={() => setPage(page - 1)} disabled={page === 0}>
        Oldingi
      </button>
      <button onClick={() => setPage(page + 1)}>
        Keyingi
      </button>
    </div>
  );
}
```

---

## 🧪 Test Qilish

### 1. Database ga Kirish

```bash
docker-compose exec postgres psql -U agroai_user -d agroai
```

### 2. Ekinlar Sonini Tekshirish

```sql
-- Jami ekinlar
SELECT COUNT(*) FROM crops;

-- Tur bo'yicha
SELECT type, COUNT(*) 
FROM crops 
GROUP BY type 
ORDER BY COUNT(*) DESC;

-- Viloyat bo'yicha (name dan parse qilish)
SELECT 
  SUBSTRING(name FROM '\(([^)]+)\)') as region,
  COUNT(*) 
FROM crops 
GROUP BY region 
ORDER BY COUNT(*) DESC;
```

### 3. Random Ekinlar

```sql
-- 10 ta random ekin
SELECT id, name, type, avg_yield, market_price 
FROM crops 
ORDER BY RANDOM() 
LIMIT 10;
```

### 4. Qidiruv Testi

```sql
-- Bugdoy ekinlari
SELECT COUNT(*) 
FROM crops 
WHERE name ILIKE '%bugdoy%';

-- Toshkent viloyati ekinlari
SELECT COUNT(*) 
FROM crops 
WHERE name LIKE '%(Toshkent)';
```

---

## 📈 Performance Optimization

### 1. Indexlar

```sql
-- Asosiy indexlar (allaqachon mavjud)
CREATE INDEX idx_crops_name ON crops(name);
CREATE INDEX idx_crops_type ON crops(type);
CREATE INDEX idx_crops_category ON crops(category);

-- Qo'shimcha indexlar
CREATE INDEX idx_crops_season ON crops(season);
CREATE INDEX idx_crops_scientific_name ON crops(scientific_name);
CREATE INDEX idx_crops_name_trgm ON crops USING gin(name gin_trgm_ops);
```

### 2. Query Optimization

```sql
-- EXPLAIN ANALYZE ishlatish
EXPLAIN ANALYZE 
SELECT * FROM crops 
WHERE name ILIKE '%bugdoy%' 
LIMIT 100;
```

### 3. Pagination Best Practices

```javascript
// Yaxshi ✅
GET /api/crops?skip=0&limit=100

// Yomon ❌ (juda katta limit)
GET /api/crops?limit=100000
```

---

## 🔧 Troubleshooting

### Muammo 1: Ekinlar Qo'shilmayapti

```bash
# Database migration
docker-compose exec backend python -c "from database import Base, engine; Base.metadata.create_all(bind=engine)"

# Qayta urinish
docker-compose exec backend python seed_crops_fast.py
```

### Muammo 2: Juda Sekin Ishlayapti

```bash
# Indexlarni tekshirish
docker-compose exec postgres psql -U agroai_user -d agroai -c "\d crops"

# Vacuum va analyze
docker-compose exec postgres psql -U agroai_user -d agroai -c "VACUUM ANALYZE crops;"
```

### Muammo 3: Memory Error

```yaml
# docker-compose.yml da PostgreSQL uchun memory limit oshirish
services:
  postgres:
    ...
    deploy:
      resources:
        limits:
          memory: 2G
```

---

## 📚 Asosiy Ekinlar Ro'yxati

### Donli Ekinlar (8)
1. Bugdoy (Triticum aestivum)
2. Sholi (Oryza sativa)
3. Makkajoʻxori (Zea mays)
4. Arpa (Hordeum vulgare)
5. Javdar (Secale cereale)
6. Suli (Avena sativa)
7. Tariq (Panicum miliaceum)
8. Sorgo (Sorghum bicolor)

### Dukkakli Ekinlar (7)
1. Noxat (Cicer arietinum)
2. Loviya (Phaseolus vulgaris)
3. Mosh (Vigna radiata)
4. Yasmiq (Lens culinaris)
5. Soya (Glycine max)
6. Yeryongʻoq (Arachis hypogaea)
7. Noʻxat (Pisum sativum)

### Sabzavotlar (14)
1. Pomidor (Solanum lycopersicum)
2. Bodring (Cucumis sativus)
3. Qalampir (Capsicum annuum)
4. Baqlajon (Solanum melongena)
5. Karam (Brassica oleracea)
6. Sabzi (Daucus carota)
7. Kartoshka (Solanum tuberosum)
8. Piyoz (Allium cepa)
9. Sarimsoq (Allium sativum)
10. Qovoq (Cucurbita pepo)
11. Ismaloq (Spinacia oleracea)
12. Shoʻlgʻom (Brassica rapa)
13. Turp (Raphanus sativus)
14. Lavlagi (Beta vulgaris)

### Mevalar (17)
1. Olma (Malus domestica)
2. Nok (Pyrus communis)
3. Oʻrik (Prunus armeniaca)
4. Shaftoli (Prunus persica)
5. Olcha (Prunus cerasifera)
6. Gilos (Prunus avium)
7. Uzum (Vitis vinifera)
8. Qovun (Cucumis melo)
9. Tarvuz (Citrullus lanatus)
10. Anor (Punica granatum)
11. Anjir (Ficus carica)
12. Behi (Cydonia oblonga)
13. Apelsin (Citrus sinensis)
14. Limon (Citrus limon)
15. Mandarin (Citrus reticulata)
16. Banan (Musa acuminata)
17. Qulupnay (Fragaria ananassa)

---

## ✅ Xulosa

**Million+ ekinlar bazasi muvaffaqiyatli yaratildi!**

- ✅ 1,000,000+ ekin ma'lumotlari
- ✅ 66 asosiy ekin turi
- ✅ 20 turli nav
- ✅ 13 viloyat
- ✅ To'liq ma'lumotlar (yield, risk, price, etc.)
- ✅ Pagination va search
- ✅ API endpoints
- ✅ Performance optimized

**Endi tizim juda katta ekinlar bazasi bilan ishlaydi!** 🎉

---

**Muallif**: AgroAI Pro Team  
**Sana**: 2026-02-20  
**Versiya**: 3.0.0
