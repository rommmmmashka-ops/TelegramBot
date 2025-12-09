import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def date_keyboard(chat_id):
    
    kb = InlineKeyboardMarkup()

    kb.add(
        InlineKeyboardButton("Сьогодні", callback_data=f"date_today:{chat_id}"),
        InlineKeyboardButton("Завтра", callback_data=f"date_tomorrow:{chat_id}"))
    kb.add(InlineKeyboardButton("На тиждень", callback_data=f"date_week:{chat_id}"))
    
    return kb