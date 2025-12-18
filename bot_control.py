import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# 1. ضع التوكن الخاص بك هنا
BOT_TOKEN = "8553198264:AAHygaPEs4VqiBWUnxZdZvOYaWsmy8f7mBk"

# 2. ضع رقم الـ ID الخاص بك هنا للأمان
MY_USER_ID = 8224195330 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("البوت يعمل! أرسل /off لإطفاء الجهاز.")

async def shutdown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id == MY_USER_ID:
        await update.message.reply_text("جاري إغلاق الجهاز...")
        os.system("shutdown /s /f /t 0")
    else:
        await update.message.reply_text("غير مسموح لك!")

if __name__ == '__main__':
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("off", shutdown))
    print("البوت شغال...")
    app.run_polling()
