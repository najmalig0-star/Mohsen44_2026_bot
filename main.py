import telebot

TOKEN =
"9016167053:AAHMbBEoC45WOpUClKdt_dvmbNnvZ-h8AaE"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "مرحباً! أنا مساعدك الذكي 🤖\nكيف يمكنني مساعدتك؟")

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(message, "وصلت رسالتك! أنا مساعدك الذكي 🤖")

bot.infinity_polling()
