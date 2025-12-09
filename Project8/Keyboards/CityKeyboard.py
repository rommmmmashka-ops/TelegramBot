import telebot
from telebot import types

from Data.Data import regions


def region_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for region in regions:
        markup.add(types.KeyboardButton(region))
    return markup


def district_keyboard(region):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for district in regions[region]:
        markup.add(types.KeyboardButton(district))
    markup.add(types.KeyboardButton("Назад"))
    return markup
