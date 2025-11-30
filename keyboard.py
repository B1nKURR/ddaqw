from telebot import types

def main_keyboard():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("Инфо"), types.KeyboardButton("Факт"))
    kb.add(types.KeyboardButton("Совет 🌿"), types.KeyboardButton("Добавить ➕"))
    kb.add(types.KeyboardButton("Сегодня"), types.KeyboardButton("Неделя"))
    return kb
