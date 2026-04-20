# 🚀 Quick Start: Advanced AI Training

## Tezkor Boshlash (1 soatda)

### 1️⃣ Kaggle API Sozlash (5 daqiqa)

```bash
# 1. Kaggle.com ga kiring
# 2. Account → Create New API Token
# 3. kaggle.json yuklab oling

# Windows
mkdir %USERPROFILE%\.kaggle
move kaggle.json %USERPROFILE%\.kaggle\

# Linux/Mac
mkdir -p ~/.kaggle
mv kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json
```

### 2️⃣ Dependencies O'rnatish (10 daqiqa)

```bash
cd ai-training
pip install -r requirements.txt

# GPU uchun (agar bor bo'lsa)
pip install tensorflow-gpu torch torchvision --upgrade
```

### 3️⃣ Datasets Yuklab Olish (30 daqiqa)

```bash
cd datasets
python download_all_datasets.py

# Yoki qo'lda:
kaggle datasets download -d emmarex/plantdisease
kaggle datasets download -d vipoooool/new-plant-diseases-dataset
```

### 4️⃣ Training Boshlash (2-4 soat)

```bash
cd ../disease_detection
python train_advanced_cnn.py

# Yoki ensemble model uchun:
python train_advanced_cnn.py --ensemble
```

### 5️⃣ Monitoring (Real-time)

```bash
# Terminal 1: TensorBoard
tensorboard --logdir=logs

# Terminal 2: Weights & Biases (optional)
wandb login
```

---

## 📊 Kutilayotgan Natijalar

| Epoch | Accuracy | Loss | Time |
|-------|----------|------|------|
| 10 | 85% | 0.45 | 20 min |
| 50 | 95% | 0.15 | 1.5 hr |
| 100 | 98% | 0.06 | 3 hr |
| 200 | 99%+ | 0.03 | 6 hr |

---

## 💻 GPU vs CPU

### GPU (Tavsiya etiladi)
- **Training vaqti**: 4-6 soat
- **Xarajat**: $3-5 (Google Colab Pro)
- **Aniqlik**: 99%+

### CPU (Sekin)
- **Training vaqti**: 3-5 kun
- **Xarajat**: Bepul
- **Aniqlik**: 95-97%

---

## 🔧 Troubleshooting

### Xatolik: "Out of Memory"
```python
# train_advanced_cnn.py da batch_size ni kamaytiring
CONFIG = {
    "batch_size": 16,  # 32 o'rniga
}
```

### Xatolik: "Dataset not found"
```bash
# Datasetni to'g'ri joyga qo'ying
ai-training/
  datasets/
    plant_diseases/
      train/
      val/
      test/
```

### Xatolik: "CUDA not available"
```bash
# GPU driver o'rnating
# NVIDIA: https://www.nvidia.com/Download/index.aspx
# Keyin TensorFlow GPU o'rnating
pip install tensorflow-gpu
```

---

## 📈 Training Tips

1. **Start Small**: Avval 10 epoch bilan test qiling
2. **Monitor**: TensorBoard orqali kuzating
3. **Save Checkpoints**: Har 10 epoch da saqlang
4. **Early Stopping**: Agar accuracy oshmas bo'lsa to'xtating
5. **Fine-tune**: Eng yaxshi modelni fine-tune qiling

---

## 🎯 Production Deploy

Training tugagach:

```bash
# 1. Modelni export qiling
python export_model.py --format=onnx

# 2. Backend ga ko'chiring
cp ../models/disease_detection_best.h5 ../../backend/ai_models/trained/

# 3. Backend ni qayta ishga tushiring
cd ../../
docker compose restart backend

# 4. Test qiling
curl -X POST http://localhost:8083/api/disease/detect \
  -F "file=@test_image.jpg"
```

---

## 📚 Qo'shimcha Resurslar

- **TensorFlow Tutorial**: https://www.tensorflow.org/tutorials
- **Kaggle Datasets**: https://www.kaggle.com/datasets
- **Papers with Code**: https://paperswithcode.com/
- **Google Colab**: https://colab.research.google.com/

---

## ❓ Savol-Javob

**Q: GPU kerakmi?**
A: Yo'q, lekin GPU bilan 100x tezroq.

**Q: Qancha vaqt ketadi?**
A: GPU bilan 4-6 soat, CPU bilan 3-5 kun.

**Q: Qancha xarajat?**
A: Google Colab Pro: $10/oy, AWS: $50-100.

**Q: 99% aniqlikka erishish mumkinmi?**
A: Ha, 1M+ ma'lumotlar va ensemble model bilan.

---

**Omad! 🚀 Savollar bo'lsa, so'rang!**
