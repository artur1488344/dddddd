import random
import telebot
from logic import  gen_pass 
bot = telebot.TeleBot("")

oR = ["орел", "решка"]
Ro = random.choice(oR)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")
@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")
@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['password'] )
def send_password(message):
    bot.reply_to(message, gen_pass(12) )

@bot.message_handler(commands=['coin'] )
def send_OR(message):
    bot.reply_to(message, Ro )

@bot.message_handler(commands=['plastic'])
def send_p(message):
    bot.reply_to(message, "добро пожаловать в программу по определению вреда пластика. Напишите вид пластика. пример: /bottle")
    
@bot.message_handler(commands=['bottle'])
def send_b(message):
    bot.reply_to(message, "пластик содержит химические вещества, которые потенциально опасны, и одноразовые изделия из пластика не перерабатываются, что перегружает системы утилизации.")
    
@bot.message_handler(commands=['plastic_bag'])
def send_b(message):
    bot.reply_to(message, "пакеты долговечны и с трудом разлагаются, а их производство требует значительных затрат энергии и ресурсов. ")

@bot.message_handler(commands=['plastic tableware'])
def send_b(message):
    bot.reply_to(message, "Пластиковая посуда может быть вредна для организма человека и окружающей среды. Это связано с тем, что пластик выделяет токсичные вещества при контакте с едой или водой, а также с тем, что пластиковый мусор загрязняет почву и воду.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
bot.polling()
