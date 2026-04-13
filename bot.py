import os, logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8668732729:AAES79ytUUZycl1mYhPi_BeaCpfXuwznAJk"
WEB_APP_URL = "https://elegant-souffle-3e377f.netlify.app/"

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = [[InlineKeyboardButton("🔐 فتح المُشفّر الآمن", web_app=WebAppInfo(url=WEB_APP_URL))]]
    await update.message.reply_text(
        "🔐 المُشفّر العربي الآمن\n"
        "اضغط الزر لفتح الأداة. المعالجة تتم على جهازك فقط.",
        reply_markup=InlineKeyboardMarkup(kb)
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("✅ البوت يعمل على السيرفر!")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()