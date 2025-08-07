import telebot

# 🔐 توکن ربات (که از BotFather گرفتی)
TELEGRAM_TOKEN = '8228909431:AAE7SRduDr5gZqu4gntM5kE-3xEticIHLM0'

# 🆔 فقط آی‌دی کاربری خودت تا بقیه نتونن استفاده کنن
TELEGRAM_USER_ID = 398599173

# 🤖 ساخت ربات با توکن
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# 📩 پاسخ به دستور /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    if message.chat.id == TELEGRAM_USER_ID:
        bot.send_message(message.chat.id, "✅ ربات فعال شد. آماده‌ایم برای ترید!")
    else:
        bot.send_message(message.chat.id, "❌ شما مجاز به استفاده از این ربات نیستید.")

# 🧠 پاسخ به هر پیام متنی دلخواه
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    if message.chat.id == TELEGRAM_USER_ID:
        bot.send_message(message.chat.id, f"پیام دریافت شد: {message.text}")
    else:
        bot.send_message(message.chat.id, "⛔ دسترسی غیرمجاز")

# 🚀 اجرای دائمی ربات
print("🤖 Bot is running...")
bot.infinity_polling()