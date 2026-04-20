#!/bin/bash
# Barcha modellarni o'qitish

echo "AgroAI Pro - Model Training"
echo "==========================="
echo ""

# Get script directory and go to root
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR/.."

# Disease Detection
echo "1. Disease Detection CNN o'qitilmoqda..."
cd ai-training/disease_detection
python3 train_cnn.py
if [ $? -eq 0 ]; then
    echo "✓ Disease model tayyor"
else
    echo "❌ Disease model xatolik"
fi
cd ../..

# Yield Forecast
echo ""
echo "2. Yield Forecast LSTM o'qitilmoqda..."
cd ai-training/yield_forecast
python3 train_lstm.py
if [ $? -eq 0 ]; then
    echo "✓ Yield model tayyor"
else
    echo "❌ Yield model xatolik"
fi
cd ../..

# Crop Decision
echo ""
echo "3. Crop Decision MCDM o'qitilmoqda..."
cd ai-training/crop_decision
python3 train_mcdm.py
if [ $? -eq 0 ]; then
    echo "✓ Decision model tayyor"
else
    echo "❌ Decision model xatolik"
fi
cd ../..

echo ""
echo "==========================="
echo "Training tugadi!"
echo "Modellar: ai-training/models/"
