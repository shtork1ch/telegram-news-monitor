import os
from dotenv import load_dotenv


load_dotenv()

class Config:
    # Токен бота
    TOKEN = os.getenv("TOKEN")

    # ID админов
    List_admin = os.getenv("ADMIN_IDS").strip().split(",")

    #ID канала
    id_chanel = os.getenv("CHANEL").split(",")
    print(f"ID каналов: {id_chanel}")
config = Config()