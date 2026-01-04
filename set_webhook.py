import requests

TOKEN = "8368008384:AAHlC4poIl84VBxAuxKLi3oZaHeNdvAqqZ4"  # вставь токен твоего бота
WEBHOOK_URL = f"https://one234-xc5v.onrender.com/{TOKEN}"  # вставь URL Render

response = requests.post(
    f"https://api.telegram.org/bot{TOKEN}/setWebhook",
    data={"url": WEBHOOK_URL}
)

print(response.text)
