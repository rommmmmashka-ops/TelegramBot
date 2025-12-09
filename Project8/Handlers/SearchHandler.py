from telebot import types
from telebot.types import ReplyKeyboardRemove
from Keyboards.CityKeyboard import region_keyboard, district_keyboard
from Data.Data import regions

user_state = {}
selected_region = {}


def district(bot, message):
    chat_id = message.chat.id
    

    if message.text == "Назад":
        user_state[chat_id]["stage"] = "choose_region"
        bot.send_message(chat_id, "Оберіть область:", reply_markup=region_keyboard())
        return
    
    region = user_state[chat_id]["region"]
    
    if message.text not in regions[region]:
        bot.send_message(chat_id, "Виберіть район зі списку.")
        return
    
    user_state[chat_id]["district"] = message.text
    user_state[chat_id]["stage"] = "choose_city"
    
    bot.send_message(chat_id, f"Район: {message.text}\nВведіть назву населеного пункту:", reply_markup=ReplyKeyboardRemove())
    
def region(bot, message):
    chat_id = message.chat.id
    
    if message.text not in regions:
        bot.send_message(chat_id, "Виберіть область зі списку.")
        return

    user_state[chat_id]["region"] = message.text
    user_state[chat_id]["stage"] = "choose_district"

    bot.send_message(
        chat_id,
        f"Область: {message.text}\nОберіть район:",
        reply_markup=district_keyboard(message.text)
    )



def register_search_handlers(bot):

    @bot.message_handler(commands=['start'])
    def start(message):
        chat_id = message.chat.id

        user_state[chat_id] = {"stage": "choose_region"}

        bot.send_message(
            chat_id,
            "Оберіть область:",
            reply_markup=region_keyboard()
        )

    @bot.message_handler(func=lambda msg: user_state.get(msg.chat.id, {}).get("stage") == "choose_region")
    def choose_region(message):
        region(bot, message)

    @bot.message_handler(func=lambda msg: user_state.get(msg.chat.id, {}).get("stage") == "choose_district")
    def choose_district(message):
        district(bot, message)

