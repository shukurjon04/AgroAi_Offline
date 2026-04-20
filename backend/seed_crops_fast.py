"""
Million+ Ekinlar Bazasini Tez Yaratish (Optimized)
PostgreSQL COPY command yordamida juda tez import
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import engine, Base
from models import Crop
import random
import csv
from io import StringIO
import psycopg2
from tqdm import tqdm

# Database yaratish
Base.metadata.create_all(bind=engine)

# Asosiy ekinlar (70+ real crops)
BASE_CROPS = [
    # Donli ekinlar (8)
    ("Bugdoy", "Triticum aestivum", "grain", "food"),
    ("Sholi", "Oryza sativa", "grain", "food"),
    ("Makkajoʻxori", "Zea mays", "grain", "food"),
    ("Arpa", "Hordeum vulgare", "grain", "food"),
    ("Javdar", "Secale cereale", "grain", "food"),
    ("Suli", "Avena sativa", "grain", "food"),
    ("Tariq", "Panicum miliaceum", "grain", "food"),
    ("Sorgo", "Sorghum bicolor", "grain", "food"),
    
    # Dukkakli ekinlar (7)
    ("Noxat", "Cicer arietinum", "legume", "food"),
    ("Loviya", "Phaseolus vulgaris", "legume", "food"),
    ("Mosh", "Vigna radiata", "legume", "food"),
    ("Yasmiq", "Lens culinaris", "legume", "food"),
    ("Soya", "Glycine max", "legume", "oil"),
    ("Yeryongʻoq", "Arachis hypogaea", "legume", "oil"),
    ("Noʻxat", "Pisum sativum", "legume", "food"),
    
    # Sabzavotlar (14)
    ("Pomidor", "Solanum lycopersicum", "vegetable", "food"),
    ("Bodring", "Cucumis sativus", "vegetable", "food"),
    ("Qalampir", "Capsicum annuum", "vegetable", "food"),
    ("Baqlajon", "Solanum melongena", "vegetable", "food"),
    ("Karam", "Brassica oleracea", "vegetable", "food"),
    ("Sabzi", "Daucus carota", "vegetable", "food"),
    ("Kartoshka", "Solanum tuberosum", "vegetable", "food"),
    ("Piyoz", "Allium cepa", "vegetable", "food"),
    ("Sarimsoq", "Allium sativum", "vegetable", "food"),
    ("Qovoq", "Cucurbita pepo", "vegetable", "food"),
    ("Ismaloq", "Spinacia oleracea", "vegetable", "food"),
    ("Shoʻlgʻom", "Brassica rapa", "vegetable", "food"),
    ("Turp", "Raphanus sativus", "vegetable", "food"),
    ("Lavlagi", "Beta vulgaris", "vegetable", "food"),
    
    # Mevalar (17)
    ("Olma", "Malus domestica", "fruit", "food"),
    ("Nok", "Pyrus communis", "fruit", "food"),
    ("Oʻrik", "Prunus armeniaca", "fruit", "food"),
    ("Shaftoli", "Prunus persica", "fruit", "food"),
    ("Olcha", "Prunus cerasifera", "fruit", "food"),
    ("Gilos", "Prunus avium", "fruit", "food"),
    ("Uzum", "Vitis vinifera", "fruit", "food"),
    ("Qovun", "Cucumis melo", "fruit", "food"),
    ("Tarvuz", "Citrullus lanatus", "fruit", "food"),
    ("Anor", "Punica granatum", "fruit", "food"),
    ("Anjir", "Ficus carica", "fruit", "food"),
    ("Behi", "Cydonia oblonga", "fruit", "food"),
    ("Apelsin", "Citrus sinensis", "fruit", "food"),
    ("Limon", "Citrus limon", "fruit", "food"),
    ("Mandarin", "Citrus reticulata", "fruit", "food"),
    ("Banan", "Musa acuminata", "fruit", "food"),
    ("Qulupnay", "Fragaria ananassa", "fruit", "food"),
    
    # Tolali ekinlar (4)
    ("Paxta", "Gossypium hirsutum", "fiber", "fiber"),
    ("Zigʻir", "Linum usitatissimum", "fiber", "fiber"),
    ("Kanop", "Cannabis sativa", "fiber", "fiber"),
    ("Jut", "Corchorus capsularis", "fiber", "fiber"),
    
    # Yog'li ekinlar (4)
    ("Kungaboqar", "Helianthus annuus", "oilseed", "oil"),
    ("Kanola", "Brassica napus", "oilseed", "oil"),
    ("Zaytun", "Olea europaea", "oilseed", "oil"),
    ("Kunjut", "Sesamum indicum", "oilseed", "oil"),
    
    # Shirinlik (2)
    ("Qandqamish", "Saccharum officinarum", "sugar", "food"),
    ("Qandlavlagi", "Beta vulgaris", "sugar", "food"),
    
    # Dorivor (7)
    ("Yalpiz", "Mentha piperita", "herb", "medicinal"),
    ("Rayhon", "Ocimum basilicum", "herb", "food"),
    ("Ukrop", "Anethum graveolens", "herb", "food"),
    ("Petrushka", "Petroselinum crispum", "herb", "food"),
    ("Koriander", "Coriandrum sativum", "herb", "food"),
    ("Zira", "Cuminum cyminum", "spice", "food"),
    ("Qorakoʻz", "Nigella sativa", "spice", "medicinal"),
    
    # Yem (3)
    ("Beda", "Medicago sativa", "forage", "feed"),
    ("Yonca", "Trifolium pratense", "forage", "feed"),
    ("Sorgum", "Sorghum sudanense", "forage", "feed"),
]

VARIETIES = [
    "Erta", "Orta", "Kech", "Yuqori hosil", "Quruqchilikka chidamli",
    "Sovuqqa chidamli", "Kasallikka chidamli", "Gibrid", "Mahalliy",
    "Import", "Seleksiya", "Organik", "Standart", "Premium", "Eksport",
    "Qishki", "Bahorgi", "Yozgi", "Kuzgi", "Universal"
]

REGIONS = [
    "Toshkent", "Samarqand", "Buxoro", "Xorazm", "Fargʻona",
    "Andijon", "Namangan", "Qashqadaryo", "Surxondaryo", "Jizzax",
    "Sirdaryo", "Navoiy", "Qoraqalpogʻiston"
]

SEASONS = ["spring", "summer", "autumn", "winter", "all_year"]
WATER_REQS = ["low", "medium", "high"]

def generate_csv_data(target_count=1000000):
    """CSV formatda ma'lumot generatsiya qilish"""
    print(f"📝 {target_count:,} ta ekin ma'lumotlarini generatsiya qilish...")
    
    csv_buffer = StringIO()
    writer = csv.writer(csv_buffer)
    
    # Header (id ni o'tkazib yuboramiz, PostgreSQL auto-increment qiladi)
    # Columns: name, scientific_name, type, category, season, avg_yield, risk_factor, 
    #          water_requirement, soil_ph_min, soil_ph_max, temp_min, temp_max, 
    #          growth_duration, market_price, description
    
    with tqdm(total=target_count, desc="Ma'lumot generatsiya") as pbar:
        for i in range(target_count):
            base_crop = random.choice(BASE_CROPS)
            variety = random.choice(VARIETIES)
            region = random.choice(REGIONS)
            
            name = f"{base_crop[0]} - {variety} ({region})"
            scientific_name = base_crop[1]
            crop_type = base_crop[2]
            category = base_crop[3]
            season = random.choice(SEASONS)
            avg_yield = round(random.uniform(2.0, 15.0), 2)
            risk_factor = round(random.uniform(0.05, 0.35), 2)
            water_req = random.choice(WATER_REQS)
            soil_ph_min = round(random.uniform(5.5, 6.5), 1)
            soil_ph_max = round(soil_ph_min + random.uniform(0.5, 2.0), 1)
            temp_min = round(random.uniform(5, 20), 1)
            temp_max = round(temp_min + random.uniform(10, 25), 1)
            growth_duration = random.randint(60, 180)
            market_price = round(random.uniform(0.5, 10.0), 2)
            description = f"{variety} navi, {region} viloyati uchun"
            
            writer.writerow([
                name, scientific_name, crop_type, category, season,
                avg_yield, risk_factor, water_req, soil_ph_min, soil_ph_max,
                temp_min, temp_max, growth_duration, market_price, description
            ])
            
            pbar.update(1)
    
    csv_buffer.seek(0)
    return csv_buffer

def seed_crops_fast(target_count=1000000):
    """PostgreSQL COPY command bilan tez import"""
    
    # Database connection
    db_url = os.getenv("DATABASE_URL", "postgresql://agroai_user:agroai_pass@localhost:5432/agroai")
    
    # Parse connection string
    if db_url.startswith("postgresql://"):
        db_url = db_url.replace("postgresql://", "")
    
    parts = db_url.split("@")
    user_pass = parts[0].split(":")
    host_db = parts[1].split("/")
    host_port = host_db[0].split(":")
    
    conn_params = {
        "user": user_pass[0],
        "password": user_pass[1],
        "host": host_port[0],
        "port": host_port[1] if len(host_port) > 1 else "5432",
        "database": host_db[1]
    }
    
    try:
        # Connect to database
        print("🔌 Database ga ulanish...")
        conn = psycopg2.connect(**conn_params)
        cursor = conn.cursor()
        
        # Check existing count
        cursor.execute("SELECT COUNT(*) FROM crops")
        existing_count = cursor.fetchone()[0]
        print(f"Mavjud ekinlar: {existing_count:,}")
        
        if existing_count >= target_count:
            print(f"✅ Database allaqachon {existing_count:,} ta ekin bilan to'ldirilgan!")
            return
        
        crops_to_add = target_count - existing_count
        print(f"\n🚀 {crops_to_add:,} ta yangi ekin qo'shilmoqda...")
        
        # Generate CSV data
        csv_data = generate_csv_data(crops_to_add)
        
        # COPY command bilan import
        print("\n📥 Database ga import qilish...")
        cursor.copy_expert(
            """
            COPY crops (name, scientific_name, type, category, season, avg_yield, 
                       risk_factor, water_requirement, soil_ph_min, soil_ph_max, 
                       temp_min, temp_max, growth_duration, market_price, description)
            FROM STDIN WITH CSV
            """,
            csv_data
        )
        
        conn.commit()
        
        # Final count
        cursor.execute("SELECT COUNT(*) FROM crops")
        final_count = cursor.fetchone()[0]
        
        print(f"\n✅ Muvaffaqiyatli yakunlandi!")
        print(f"Jami ekinlar: {final_count:,}")
        
        # Statistics
        print("\n📊 Ekinlar statistikasi:")
        cursor.execute("""
            SELECT type, COUNT(*) as count 
            FROM crops 
            GROUP BY type 
            ORDER BY count DESC
        """)
        for row in cursor.fetchall():
            print(f"  - {row[0]}: {row[1]:,}")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ Xatolik: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("=" * 70)
    print("🌾 MILLION+ EKINLAR BAZASINI TEZ YARATISH (OPTIMIZED)")
    print("=" * 70)
    
    # Target: 1 million crops
    target = 1_000_000
    
    print(f"\nMaqsad: {target:,} ta ekin")
    print("PostgreSQL COPY command ishlatiladi (juda tez!)")
    print("Bu jarayon 1-2 daqiqa davom etadi...\n")
    
    seed_crops_fast(target)
    
    print("\n" + "=" * 70)
    print("✅ BAJARILDI!")
    print("=" * 70)
