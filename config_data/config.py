from dotenv import find_dotenv, load_dotenv

import os


if not find_dotenv():
    exit("Переменные окружения не загружены")
else:
    load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("API_KEY")