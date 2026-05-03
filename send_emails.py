import sqlite3
import requests
import smtplib
from email.mime.text import MIMEText
import os

EMAIL = os.environ["EMAIL"]
APP_PASSWORD = os.environ["APP_PASSWORD"]
WEATHER_API_KEY = os.environ["WEATHER_API_KEY"]

def get_weather(city):
    url = f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={city}"
    res = requests.get(url).json()

    temp = res["current"]["temp_c"]
    condition = res["current"]["condition"]["text"]

    return f"{city}: {temp}°C, {condition}"

def send_email(to_email, message):
    msg = MIMEText(message)
    msg["Subject"] = "🌤️ Daily Weather"
    msg["From"] = EMAIL
    msg["To"] = to_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL, APP_PASSWORD)
        server.send_message(msg)

def main():
    conn = sqlite3.connect("users.db")
    users = conn.execute("SELECT email, city FROM users").fetchall()
    conn.close()

    for email, city in users:
        weather = get_weather(city)
        message = f"Good morning!\n\n{weather}"
        send_email(email, message)

if __name__ == "__main__":
    main()