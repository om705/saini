#🇳‌🇮‌🇰‌🇭‌🇮‌🇱‌
# Add your details here and then deploy by clicking on HEROKU Deploy button
import os
from os import environ

API_ID = int(environ.get("API_ID", "22114233"))
API_HASH = environ.get("API_HASH", "d7abcec5c967414fadb1d438fa05ebea")
BOT_TOKEN = environ.get("BOT_TOKEN", "7892210477:AAHdLvSipdbX0LbZjyS55o2Kob-Ir_kD5iU")

OWNER = int(environ.get("OWNER", "1403488629"))
CREDIT = environ.get("CREDIT", "Universe")

TOTAL_USER = os.environ.get('TOTAL_USERS', '1403488629').split(',')
TOTAL_USERS = [int(user_id) for user_id in TOTAL_USER]

AUTH_USER = os.environ.get('AUTH_USERS', '1403488629').split(',')
AUTH_USERS = [int(user_id) for user_id in AUTH_USER]
if int(OWNER) not in AUTH_USERS:
    AUTH_USERS.append(int(OWNER))
  
#WEBHOOK = True  # Don't change this
#PORT = int(os.environ.get("PORT", 8080))  # Default to 8000 if not set

