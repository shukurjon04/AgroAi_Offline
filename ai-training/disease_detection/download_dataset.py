"""
PlantVillage va Kaggle datasetlarni yuklab olish
"""
import os
import kaggle
import zipfile
import shutil

def download_plantvillage():
    """PlantVillage dataset yuklab olish"""
    print("PlantVillage dataset yuklanmoqda...")
    
    # Kaggle API orqali yuklab olish
    # kaggle datasets download -d abdallahalidev/plantvillage-dataset
    os.system('kaggle datasets download -d abdallahalidev/plantvillage-dataset')
    
    # Unzip
    with zipfile.ZipFile('plantvillage-dataset.zip', 'r') as zip_ref:
        zip_ref.extractall('datasets/plant_disease')
    
    os.remove('plantvillage-dataset.zip')
    print("PlantVillage dataset tayyor!")

def download_additional_datasets():
    """Qo'shimcha datasetlar"""
    datasets = [
        'vipoooool/new-plant-diseases-dataset',
        'emmarex/plantdisease'
    ]
    
    for dataset in datasets:
        print(f"Yuklanmoqda: {dataset}")
        try:
            os.system(f'kaggle datasets download -d {dataset}')
            # Extract va merge qilish
        except Exception as e:
            print(f"Xatolik: {e}")

def organize_dataset():
    """Datasetni tashkil qilish"""
    # Barcha rasmlarni kategoriyalar bo'yicha ajratish
    # healthy, diseased, severity levels
    pass

if __name__ == '__main__':
    # Kaggle API key sozlash kerak: ~/.kaggle/kaggle.json
    print("Dataset yuklab olish boshlandi...")
    print("Kaggle API key kerak: https://www.kaggle.com/settings")
    
    download_plantvillage()
    download_additional_datasets()
    organize_dataset()
    
    print("Barcha datasetlar tayyor!")
