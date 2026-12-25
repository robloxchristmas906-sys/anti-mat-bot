import os
import re
import threading
from flask import Flask
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

web = Flask(__name__)

@web.route("/")
def home():
    return "ANTI MAT BOT is running! 🛡️"

def run_web():
    web.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

BAD_WORDS = [
    "блять", "блядь", "сука", "хуй",
    "пизда", "пиздец", "ебать", "нахуй",
    "мудак", "долбоеб"
]

def contains_bad_word(text):
    text = text.lower().replace("ё", "е")
    for word in BAD_WORDS:
        pattern = r"(?<![а-яa-z])" + re.escape(word) + r"(?![а-яa-z])"
        if re.search(pattern, text):
            return True
    return False

async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message
    if not message or not message.text:
        return

    if contains_bad_word(message.text):
        try:
            await message.delete()
            await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text="🤬 Мат запрещён! Пожалуйста, выражайся культурно."
            )
        except Exception as e:
            print("Ошибка:", e)

def main():
    threading.Thread(target=run_web, daemon=True).start()

    token = os.environ["BOT_TOKEN"]
    app = Application.builder().token(token).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_message))

    print("ANTI MAT BOT запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
