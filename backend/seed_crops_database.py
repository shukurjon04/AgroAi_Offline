"""
Million+ Ekinlar Bazasini Yaratish
Bu script 1,000,000+ ekin ma'lumotlarini database ga kiritadi
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Crop
import random
from tqdm import tqdm

# Database yaratish
Base.metadata.create_all(bind=engine)

# Asosiy ekinlar ro'yxati (real data)
BASE_CROPS = [
    # Donli ekinlar
    {"name": "Bugdoy", "scientific_name": "Triticum aestivum", "type": "grain", "category": "food"},
    {"name": "Sholi", "scientific_name": "Oryza sativa", "type": "grain", "category": "food"},
    {"name": "Makkajoʻxori", "scientific_name": "Zea mays", "type": "grain", "category": "food"},
    {"name": "Arpa", "scientific_name": "Hordeum vulgare", "type": "grain", "category": "food"},
    {"name": "Javdar", "scientific_name": "Secale cereale", "type": "grain", "category": "food"},
    {"name": "Suli", "scientific_name": "Avena sativa", "type": "grain", "category": "food"},
    {"name": "Tariq", "scientific_name": "Panicum miliaceum", "type": "grain", "category": "food"},
    {"name": "Sorgo", "scientific_name": "Sorghum bicolor", "type": "grain", "category": "food"},
    
    # Dukkakli ekinlar
    {"name": "Noxat", "scientific_name": "Cicer arietinum", "type": "legume", "category": "food"},
    {"name": "Loviya", "scientific_name": "Phaseolus vulgaris", "type": "legume", "category": "food"},
    {"name": "Mosh", "scientific_name": "Vigna radiata", "type": "legume", "category": "food"},
    {"name": "Yasmiq", "scientific_name": "Lens culinaris", "type": "legume", "category": "food"},
    {"name": "Soya", "scientific_name": "Glycine max", "type": "legume", "category": "oil"},
    {"name": "Yeryongʻoq", "scientific_name": "Arachis hypogaea", "type": "legume", "category": "oil"},
    {"name": "Noʻxat", "scientific_name": "Pisum sativum", "type": "legume", "category": "food"},
    
    # Sabzavotlar
    {"name": "Pomidor", "scientific_name": "Solanum lycopersicum", "type": "vegetable", "category": "food"},
    {"name": "Bodring", "scientific_name": "Cucumis sativus", "type": "vegetable", "category": "food"},
    {"name": "Qalampir", "scientific_name": "Capsicum annuum", "type": "vegetable", "category": "food"},
    {"name": "Baqlajon", "scientific_name": "Solanum melongena", "type": "vegetable", "category": "food"},
    {"name": "Karam", "scientific_name": "Brassica oleracea", "type": "vegetable", "category": "food"},
    {"name": "Sabzi", "scientific_name": "Daucus carota", "type": "vegetable", "category": "food"},
    {"name": "Kartoshka", "scientific_name": "Solanum tuberosum", "type": "vegetable", "category": "food"},
    {"name": "Piyoz", "scientific_name": "Allium cepa", "type": "vegetable", "category": "food"},
    {"name": "Sarimsoq", "scientific_name": "Allium sativum", "type": "vegetable", "category": "food"},
    {"name": "Qovoq", "scientific_name": "Cucurbita pepo", "type": "vegetable", "category": "food"},
    {"name": "Ismaloq", "scientific_name": "Spinacia oleracea", "type": "vegetable", "category": "food"},
    {"name": "Shoʻlgʻom", "scientific_name": "Brassica rapa", "type": "vegetable", "category": "food"},
    {"name": "Turp", "scientific_name": "Raphanus sativus", "type": "vegetable", "category": "food"},
    {"name": "Lavlagi", "scientific_name": "Beta vulgaris", "type": "vegetable", "category": "food"},
    
    # Mevalar
    {"name": "Olma", "scientific_name": "Malus domestica", "type": "fruit", "category": "food"},
    {"name": "Nok", "scientific_name": "Pyrus communis", "type": "fruit", "category": "food"},
    {"name": "Oʻrik", "scientific_name": "Prunus armeniaca", "type": "fruit", "category": "food"},
    {"name": "Shaftoli", "scientific_name": "Prunus persica", "type": "fruit", "category": "food"},
    {"name": "Olcha", "scientific_name": "Prunus cerasifera", "type": "fruit", "category": "food"},
    {"name": "Gilos", "scientific_name": "Prunus avium", "type": "fruit", "category": "food"},
    {"name": "Uzum", "scientific_name": "Vitis vinifera", "type": "fruit", "category": "food"},
    {"name": "Qovun", "scientific_name": "Cucumis melo", "type": "fruit", "category": "food"},
    {"name": "Tarvuz", "scientific_name": "Citrullus lanatus", "type": "fruit", "category": "food"},
    {"name": "Anor", "scientific_name": "Punica granatum", "type": "fruit", "category": "food"},
    {"name": "Anjir", "scientific_name": "Ficus carica", "type": "fruit", "category": "food"},
    {"name": "Behi", "scientific_name": "Cydonia oblonga", "type": "fruit", "category": "food"},
    {"name": "Apelsin", "scientific_name": "Citrus sinensis", "type": "fruit", "category": "food"},
    {"name": "Limon", "scientific_name": "Citrus limon", "type": "fruit", "category": "food"},
    {"name": "Mandarin", "scientific_name": "Citrus reticulata", "type": "fruit", "category": "food"},
    {"name": "Banan", "scientific_name": "Musa acuminata", "type": "fruit", "category": "food"},
    {"name": "Qulupnay", "scientific_name": "Fragaria ananassa", "type": "fruit", "category": "food"},
    
    # Tolali ekinlar
    {"name": "Paxta", "scientific_name": "Gossypium hirsutum", "type": "fiber", "category": "fiber"},
    {"name": "Zig'ir", "scientific_name": "Linum usitatissimum", "type": "fiber", "category": "fiber"},
    {"name": "Kanop", "scientific_name": "Cannabis sativa", "type": "fiber", "category": "fiber"},
    {"name": "Jut", "scientific_name": "Corchorus capsularis", "type": "fiber", "category": "fiber"},
    
    # Yog'li ekinlar
    {"name": "Kungaboqar", "scientific_name": "Helianthus annuus", "type": "oilseed", "category": "oil"},
    {"name": "Kanola", "scientific_name": "Brassica napus", "type": "oilseed", "category": "oil"},
    {"name": "Zaytun", "scientific_name": "Olea europaea", "type": "oilseed", "category": "oil"},
    {"name": "Kunjut", "scientific_name": "Sesamum indicum", "type": "oilseed", "category": "oil"},
    
    # Shirinlik ekinlari
    {"name": "Qandqamish", "scientific_name": "Saccharum officinarum", "type": "sugar", "category": "food"},
    {"name": "Qandlavlagi", "scientific_name": "Beta vulgaris", "type": "sugar", "category": "food"},
    
    # Dorivor oʻsimliklar
    {"name": "Yalpiz", "scientific_name": "Mentha piperita", "type": "herb", "category": "medicinal"},
    {"name": "Rayhon", "scientific_name": "Ocimum basilicum", "type": "herb", "category": "food"},
    {"name": "Ukrop", "scientific_name": "Anethum graveolens", "type": "herb", "category": "food"},
    {"name": "Petrushka", "scientific_name": "Petroselinum crispum", "type": "herb", "category": "food"},
    {"name": "Koriander", "scientific_name": "Coriandrum sativum", "type": "herb", "category": "food"},
    {"name": "Zira", "scientific_name": "Cuminum cyminum", "type": "spice", "category": "food"},
    {"name": "Qorakoʻz", "scientific_name": "Nigella sativa", "type": "spice", "category": "medicinal"},
    
    # Yem ekinlari
    {"name": "Beda", "scientific_name": "Medicago sativa", "type": "forage", "category": "feed"},
    {"name": "Yonca", "scientific_name": "Trifolium pratense", "type": "forage", "category": "feed"},
    {"name": "Sorgum", "scientific_name": "Sorghum sudanense", "type": "forage", "category": "feed"},
]

# Navlar va variantlar
VARIETIES = [
    "Erta pishuvchi", "Oʻrta pishuvchi", "Kech pishuvchi",
    "Yuqori hosildor", "Quruqchilikka chidamli", "Sovuqqa chidamli",
    "Kasallikka chidamli", "Hasharotlarga chidamli", "Gibrid",
    "Mahalliy nav", "Import nav", "Seleksiya nav",
    "Organik", "GMO", "Standart", "Premium", "Eksport",
    "Qishki", "Bahorgi", "Yozgi", "Kuzgi"
]

REGIONS = [
    "Toshkent", "Samarqand", "Buxoro", "Xorazm", "Fargʻona",
    "Andijon", "Namangan", "Qashqadaryo", "Surxondaryo", "Jizzax",
    "Sirdaryo", "Navoiy", "Qoraqalpogʻiston"
]

SOIL_TYPES = ["loam", "clay", "sandy", "silt", "peat", "chalk"]
SEASONS = ["spring", "summer", "autumn", "winter", "all_year"]
WATER_REQS = ["low", "medium", "high"]

def generate_crop_data(base_crop, variety, region, index):
    """Ekin ma'lumotlarini generatsiya qilish"""
    name = f"{base_crop['name']} - {variety} ({region})"
    
    # Random parametrlar
    avg_yield = round(random.uniform(2.0, 15.0), 2)
    risk_factor = round(random.uniform(0.05, 0.35), 2)
    soil_ph_min = round(random.uniform(5.5, 6.5), 1)
    soil_ph_max = round(soil_ph_min + random.uniform(0.5, 2.0), 1)
    temp_min = round(random.uniform(5, 20), 1)
    temp_max = round(temp_min + random.uniform(10, 25), 1)
    growth_duration = random.randint(60, 180)
    market_price = round(random.uniform(0.5, 10.0), 2)
    
    return {
        "name": name,
        "scientific_name": base_crop.get("scientific_name", "Unknown"),
        "type": base_crop["type"],
        "category": base_crop["category"],
        "season": random.choice(SEASONS),
        "avg_yield": avg_yield,
        "risk_factor": risk_factor,
        "water_requirement": random.choice(WATER_REQS),
        "soil_ph_min": soil_ph_min,
        "soil_ph_max": soil_ph_max,
        "temp_min": temp_min,
        "temp_max": temp_max,
        "growth_duration": growth_duration,
        "market_price": market_price,
        "description": f"{variety} navi, {region} viloyati uchun moslashtirilgan"
    }

def seed_crops(target_count=1000000):
    """Million+ ekinlarni database ga kiritish"""
    db = SessionLocal()
    
    try:
        # Mavjud ekinlar sonini tekshirish
        existing_count = db.query(Crop).count()
        print(f"Mavjud ekinlar: {existing_count}")
        
        if existing_count >= target_count:
            print(f"Database allaqachon {existing_count} ta ekin bilan to'ldirilgan!")
            return
        
        # Qancha ekin qo'shish kerak
        crops_to_add = target_count - existing_count
        print(f"\n{crops_to_add:,} ta yangi ekin qo'shilmoqda...")
        
        # Batch insert uchun
        batch_size = 10000
        batch = []
        
        # Progress bar
        with tqdm(total=crops_to_add, desc="Ekinlar qo'shilmoqda") as pbar:
            index = existing_count
            
            while index < target_count:
                # Random base crop tanlash
                base_crop = random.choice(BASE_CROPS)
                variety = random.choice(VARIETIES)
                region = random.choice(REGIONS)
                
                # Ekin ma'lumotlarini generatsiya qilish
                crop_data = generate_crop_data(base_crop, variety, region, index)
                
                # Crop obyekti yaratish
                crop = Crop(**crop_data)
                batch.append(crop)
                
                # Batch to'lsa database ga yozish
                if len(batch) >= batch_size:
                    db.bulk_save_objects(batch)
                    db.commit()
                    pbar.update(len(batch))
                    batch = []
                
                index += 1
            
            # Qolgan batchni yozish
            if batch:
                db.bulk_save_objects(batch)
                db.commit()
                pbar.update(len(batch))
        
        # Yakuniy statistika
        final_count = db.query(Crop).count()
        print(f"\n✅ Muvaffaqiyatli yakunlandi!")
        print(f"Jami ekinlar: {final_count:,}")
        
        # Statistika
        print("\n📊 Ekinlar statistikasi:")
        for crop_type in ["grain", "legume", "vegetable", "fruit", "fiber", "oilseed"]:
            count = db.query(Crop).filter(Crop.type == crop_type).count()
            print(f"  - {crop_type}: {count:,}")
        
    except Exception as e:
        print(f"❌ Xatolik: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("=" * 60)
    print("🌾 MILLION+ EKINLAR BAZASINI YARATISH")
    print("=" * 60)
    
    # Target: 1 million+ crops
    target = 1_000_000
    
    print(f"\nMaqsad: {target:,} ta ekin")
    print("Bu jarayon bir necha daqiqa davom etishi mumkin...\n")
    
    seed_crops(target)
    
    print("\n" + "=" * 60)
    print("✅ BAJARILDI!")
    print("=" * 60)
