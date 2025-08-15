import telebot
from telebot import types

TOKEN = "7249270922:AAETrLX2F08bpBvcvfjOLrSDRnJeZsvubEQ"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("📢 Телеграм канал")
    btn2 = types.KeyboardButton("▶️ YouTube канал")
    btn3 = types.KeyboardButton("📸 Instagram")
    btn4 = types.KeyboardButton("🎵 TikTok")
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id, "Выбери нужный пункт:", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if message.text == "📢 Телеграм канал":
        bot.send_message(message.chat.id, "Наш Телеграм Канал https://t.me/+mfeyJMzMC4ViZDli")
    elif message.text == "▶️ YouTube канал":
        bot.send_message(message.chat.id, "Наш Ютуб Канал https://youtube.com/@darkweit?si=B3SAoC3bjn05tTS9")
    elif message.text == "📸 Instagram":
        bot.send_message(message.chat.id, "Наш Инстаграм http://instagram.com/dark_weit")
    elif message.text == "🎵 TikTok":
        bot.send_message(message.chat.id, "Наш Тик Ток https://www.tiktok.com/@weitofficial?_t=ZS-8yuBmLItByO&_r=1")
    else:
        bot.send_message(message.chat.id, "Выбери пункт из меню.")

bot.polling()