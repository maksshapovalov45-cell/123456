from flask import Flask, request
import telebot

TOKEN = "8368008384:AAHlC4poIl84VBxAuxKLi3oZaHeNdvAqqZ4"
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)

# Telegram webhook endpoint
@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    json_str = request.get_data().decode("utf-8")
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "", 200

# тестовая страница
@app.route("/")
def index():
    return "Bot is running!"
