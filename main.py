import telebot
import db
import facts
import tips
from telebot import types

bot = telebot.TeleBot("8028929927:AAHtwzyyExzaId4z9W_Xz33aWb-KtnITZM4")

def make_keyboard():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)

    b1 = types.KeyboardButton("ℹ️ Инфо")
    b2 = types.KeyboardButton("💡 Совет")
    b3 = types.KeyboardButton("🌍 Факт")
    b4 = types.KeyboardButton("➕ Добавить")
    b5 = types.KeyboardButton("📅 Сегодня")
    b6 = types.KeyboardButton("📊 Статистика")

    kb.add(b1, b2, b3, b4, b5, b6)
    return kb

@bot.message_handler(commands=['hello'])
def hello(message):
    bot.send_message(message.chat.id, "Привет! 🌿 Я экобот!", reply_markup=make_keyboard())

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.send_message(message.chat.id,
    "/hello\n/help\n/info\n/tips\n/add\n/today\n/stats\n/fact",
    reply_markup=make_keyboard())

@bot.message_handler(commands=['info'])
def info(message):
    bot.send_message(message.chat.id, "Этот бот помогает сохранять природу 🌎", reply_markup=make_keyboard())

@bot.message_handler(commands=['tips'])
def show_tips(message):
    bot.send_message(message.chat.id, "\n".join(tips.get_tips()), reply_markup=make_keyboard())

@bot.message_handler(commands=['fact'])
def fact_cmd(message):
    bot.send_message(message.chat.id, facts.get_fact(), reply_markup=make_keyboard())

@bot.message_handler(commands=['add'])
def add_cmd(message):
    msg = bot.send_message(message.chat.id, "Напиши, что хорошего ты сделал 🌱")
    bot.register_next_step_handler(msg, save_action)

def save_action(message):
    db.add_action(message.from_user.id, message.text)
    bot.send_message(message.chat.id, "Записал! 👍", reply_markup=make_keyboard())

@bot.message_handler(commands=['today'])
def today_cmd(message):
    actions = db.get_today(message.from_user.id)
    if not actions:
        bot.reply_to(message, "Сегодня пока ничего 🌤️")
        return
    text = "Сегодня ты сделал:\n" + "\n".join(actions)
    bot.reply_to(message, text)

@bot.message_handler(commands=['stats'])
def stats_cmd(message):
    count = db.get_stats(message.from_user.id)
    bot.send_message(message.chat.id, f"📊 Ты сделал {count} полезных действий! 💚", reply_markup=make_keyboard())

@bot.message_handler(func=lambda m: True)
def buttons(message):
    t = message.text.lower()

    if t == "ℹ️ инфо":
        info(message)

    elif t == "💡 совет":
        show_tips(message)

    elif t == "🌍 факт":
        fact_cmd(message)

    elif t == "➕ добавить":
        add_cmd(message)

    elif t == "📅 сегодня":
        today_cmd(message)

    elif t == "📊 статистика":
        stats_cmd(message)

    else:
        bot.send_message(message.chat.id, "Выбери кнопку 👇", reply_markup=make_keyboard())

bot.polling()
