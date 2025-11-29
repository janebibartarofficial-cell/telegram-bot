from telegram import Bot
import time
import os

TOKEN = "8399449656:AAHyB3uvaZ_dIuBP5xGjhybKpFlSO6JPX2g"
ADMIN = "5165265687"

bot = Bot(TOKEN)

while True:
    try:
        bot.send_message(ADMIN, "🤖 ربات فعال است")
        time.sleep(3600)  # هر 1 ساعت پیام بده
    except Exception as e:
        print("خطا:", e)
        time.sleep(60)
