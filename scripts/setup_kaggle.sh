#!/bin/bash
# Kaggle API setup script

echo "Kaggle API Setup"
echo "================"
echo ""
echo "1. Kaggle.com ga kiring"
echo "2. Account → API → Create New API Token"
echo "3. kaggle.json faylini yuklab oling"
echo ""

# Create .kaggle directory
mkdir -p ~/.kaggle

# Check if kaggle.json exists
if [ -f "kaggle.json" ]; then
    echo "kaggle.json topildi, ko'chirilmoqda..."
    cp kaggle.json ~/.kaggle/
    chmod 600 ~/.kaggle/kaggle.json
    echo "✓ Kaggle API sozlandi!"
else
    echo "❌ kaggle.json topilmadi"
    echo "Iltimos kaggle.json faylini shu papkaga joylashtiring"
    exit 1
fi

# Test
echo ""
echo "Test qilinmoqda..."
kaggle datasets list --page-size 5

if [ $? -eq 0 ]; then
    echo "✓ Kaggle API ishlayapti!"
else
    echo "❌ Xatolik: Kaggle API ishlamayapti"
    exit 1
fi
