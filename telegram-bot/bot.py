import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

API_URL = os.getenv('API_URL', 'http://localhost:8000')
BOT_TOKEN = os.getenv('BOT_TOKEN', 'YOUR_BOT_TOKEN')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌾 AgroAI Pro botiga xush kelibsiz!\n\n"
        "Quyidagi buyruqlardan foydalaning:\n"
        "/recommend - Ekin tanlash tavsiyasi\n"
        "/forecast - Hosil prognozi\n"
        "/help - Yordam"
    )

async def recommend(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Ekin tanlash uchun quyidagi ma'lumotlarni yuboring:\n"
        "Yer maydoni, tuproq turi, joylashuv, byudjet\n\n"
        "Masalan: 10 loam Toshkent 5000"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    parts = text.split()
    
    if len(parts) >= 4:
        try:
            land_area = float(parts[0])
            soil_type = parts[1]
            location = parts[2]
            budget = float(parts[3])
            
            response = requests.post(f"{API_URL}/api/decision/recommend", json={
                "land_area": land_area,
                "soil_type": soil_type,
                "location": location,
                "budget": budget,
                "goal": "max_profit"
            })
            
            if response.status_code == 200:
                data = response.json()
                await update.message.reply_text(
                    f"✅ Tavsiya:\n\n"
                    f"🌾 Ekin: {data['recommended_crop']}\n"
                    f"📊 Hosil: {data['expected_yield']} tonna\n"
                    f"💰 Foyda: ${data['profit']}\n"
                    f"⚠️ Risk: {data['risk']*100:.1f}%\n"
                    f"⏱ Muddat: {data['harvest_months']} oy"
                )
            else:
                await update.message.reply_text("❌ Xatolik yuz berdi")
        except Exception as e:
            await update.message.reply_text(f"❌ Xatolik: {str(e)}")
    else:
        await update.message.reply_text(
            "Noto'g'ri format. Masalan:\n10 loam Toshkent 5000"
        )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("recommend", recommend))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("Bot ishga tushdi...")
    app.run_polling()

if __name__ == '__main__':
    main()
