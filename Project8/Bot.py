import telebot
from telebot import types

from Parsers.Parser import get_week_weather, get_today_weather, get_tomorrow_weather
from Config import TOKEN

from Handlers.SearchHandler import register_search_handlers
from Handlers.WeatherHandler import register_weather_handlers

from Parsers.CityFinder import regions_dict, save_file

def main():
    
    #save_file(regions_dict())
    bot = telebot.TeleBot(TOKEN)
    
    register_search_handlers(bot)
    register_weather_handlers(bot, get_today_weather, get_tomorrow_weather, get_week_weather)
    
    print("Бот запущено!")
    bot.infinity_polling()

if __name__=="__main__":
    main()

