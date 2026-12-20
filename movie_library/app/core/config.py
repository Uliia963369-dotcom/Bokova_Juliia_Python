# Конфигурация приложения
#Загрузка и хранение настроек из переменных окружения
import os
from pathlib import Path
 
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
    raise ValueError("SECRET_KEY не найцден в файле .env")