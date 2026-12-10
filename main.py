import requests
import json

# TELEGRAM
open_weather_url = 'https://api.openweathermap.org/data/2.5/forecast'
bot_token = '9052160568:AAFZQJvsMSF5EQQU91GQ4_PKbWjFj3CfakY'
chat_id = '6530416678'
open_weather_api= '18bc6f55efb9537851c5c488f0d4122c'

parameters = {
    "lat": 26.4499,
    "lon": 80.3319,
    "appid": open_weather_api,
    "cnt": 4,
    "units": "metric"
}

# GET WEATHER DATA

response = requests.get(
    url=open_weather_url,
    params=parameters,
    timeout=15
)

response.raise_for_status()

data = response.json()

# CHECK RAIN CONDITION

will_rain = False

for hour_data in data["list"]:

    condition_code = hour_data["weather"][0]["id"]

    print("Weather ID:", condition_code)

    if condition_code < 700:
        will_rain = True

# CREATE MESSAGE

if will_rain:
    text = "Bring an umbrella! Rain or other precipitation may occur."
else:
    text = "I don't think an umbrella is necessary."

print(text)

# SEND TELEGRAM MESSAGE

telegram_url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

payload = {
    "chat_id": chat_id,
    "text": text
}

telegram_response = requests.post(
    telegram_url,
    data=payload,
    timeout=15
)

telegram_response.raise_for_status()

print("Telegram message sent successfully!")