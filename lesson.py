import  telebot
from telebot import types
import random

bot = telebot.TeleBot('7722483195:AAFOzuMTzHijIWREm8tunKBh3RgFguWePl0')
# @bot.message_handler(commands=['start'])
# def start(message):
#     t = f'Саламатсызбы {message.from_user.first_name}!'
#     bot.send_message(message.chat.id, t)
#
# @bot.message_handler(commands=['help'])
# def help_cmd(message):
#     text = (
#         'Жардам буйруктары:\n'
#             '/start-башто\n'
#             '/info-бот тууралуу\n'
#             '/hello-саламдашуу\n'
#             '/id-сиздин ID'
#     )
#     bot.send_message(message.chat.id, text)
#
# @bot.message_handler(commands=['info'])
# def info_cmd(message):
#     bot.send_message(message.chat.id, 'Бул менин тесттик Telegram ботум!')
#
# @bot.message_handler(commands=['hello'])
# def hello_cmd(message):
#     bot.send_message(message.chat.id,'Салам! Кантипжардам бере алам?')
#
# @bot.message_handler(commands=['id'])
# def id_cmd(message):
#     bot.send_message(message.chat.id, f'Сиздин Telegram ID: {message.from_user.id}')
#
#
# bot.polling(none_stop=True)
#
#
# "class work"
#
# bot = telebot.TeleBot('7722483195:AAFOzuMTzHijIWREm8tunKBh3RgFguWePl0')
#
# compliment = [
#     'Бетиндин жарымын кетирчи ато албай коет!',
#     'Кунуго сигарет чегип жургонгдойсунго',
#     'Шалпыйбай жылмайган суротунду кетирчи',
#     'Капатан жакшылык корбогондойго',
#     'Аиииий ай бугун ажайыпсынго',
# ]
# @bot.message_handler(commands=['start'])
# def start(message):
#     t = f'Саламатсызбы {message.from_user.first_name}!'
#     bot.send_message(message.chat.id, t)
# @bot.message_handler(content_types=['text'])
# def set_user(message):
#     if message.text == 'Hi':
#         bot.send_message(message.chat.id, 'Кандайсын алтышка')
#     elif message.text == 'Pic':
#         bot.send_photo(message.chat.id, open('media/img/animated_logo.webp', 'rb'))
#     else:
#         bot.send_message(message.chat.id, 'Мен сизди тушунбой жатам')
#
# @bot.message_handler(content_types=['photo'])
# def handler_photo(message):
#     compliments = random.choice(compliment)
#     bot.send_message(message.chat.id, random.choice(compliments))
#
# bot.polling(none_stop=True)

# "Кнопки"

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('Поздороваться')
    btn2 = types.KeyboardButton('Задать вопрос')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, text='Вебери кнопку ниже', reply_markup=markup)

@bot.message_handler(content_types=['text'])
def func(message):
    if (message.text == 'Поздороваться'):
        bot.send_message(message.chat.id, text=f'Привет ... {message.from_user.first_name}')

    elif (message.text == 'Задать вопрос?'):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('кто мой создатель?')
        btn2 = types.KeyboardButton('Что я могу?')
        btn3 = types.KeyboardButton('Вернутся в главную меню!')
        markup.add(btn1, btn2, btn3)
        bot.send_message(message.chat.id, text='Выбери вопрос',reply_markup=markup)

    elif (message.text == 'кто мой создатель?'):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bot.send_message(message.chat.id, text=f'Мой создатель Азамат',reply_markup=markup)

    elif (message.text == 'Что я могу?'):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        bot.send_message(message.chat.id, text=f'Я могу отвечать на простые вопросы и отправлять фотки',reply_markup=markup)

    elif (message.text == 'Вернутся в главную меню!'):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton('Поздороваться')
        btn2 = types.KeyboardButton('Задать вопрос?')
        markup.add(btn1,btn2)
        bot.send_message(message.chat.id, text=f'Вы вернулись в главную меню!',reply_markup=markup)



bot.polling(none_stop=True)






























