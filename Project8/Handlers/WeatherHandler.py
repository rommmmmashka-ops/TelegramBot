from Handlers.SearchHandler import user_state, district
from Keyboards.DateKeyboard import date_keyboard
from telebot.types import Message, CallbackQuery



def register_weather_handlers(bot, get_weather_today, get_weather_tomorrow, get_weather_week):
    
    @bot.message_handler(func=lambda msg: msg.text == "Назад")
    def go_back(message):
        chat_id = message.chat.id

        if chat_id not in user_state:
            user_state[chat_id] = {}

        user_state[chat_id]["stage"] = "choose_district"
        district(bot, message)
        return
    
    @bot.message_handler(func=lambda msg: msg.text and user_state.get(msg.chat.id, {}).get("stage") == "choose_city")
    def after_city_input(message: Message):
        chat_id = message.chat.id
        
        user_state[chat_id]["city"] = message.text.strip()
        user_state[chat_id]["stage"] = "choose_date"
        
        region = user_state[chat_id]["region"]
        distrikt = user_state[chat_id]["district"]
        city = user_state[chat_id]["city"]
        
        print(user_state)
        
        bot.send_message(
            message.chat.id,
            f"Обрано: {city}\nОберіть дату прогнозу:",
            reply_markup=date_keyboard(chat_id)
        )

    @bot.callback_query_handler(func=lambda call: call.data.startswith("date_"))
    def handle_date_selection(call: CallbackQuery):
        action, chat_id = call.data.split(":")
        chat_id = int(chat_id)
        
        city = user_state[chat_id]["city"]
        distrikt = user_state[chat_id]["district"].split()[0]
        region = user_state[chat_id]["region"].split()[0]
        
        
        if action == "date_today":
            weather = get_weather_today(city, distrikt, region)
        elif action == "date_tomorrow":
            weather = get_weather_tomorrow(city, distrikt, region)
        elif action == "date_week":
            weather = get_weather_week(city, distrikt, region)


        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, weather)
    
    
