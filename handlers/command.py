from aiogram import Router, Bot
from aiogram.filters import Command,CommandStart
from aiogram.types import Message
import asyncio

from config import config
import parsing.parser as parser

router = Router()
@router.message(CommandStart())
async def echo(message: Message):
    for chanel in config.id_chanel:
        await message.bot.send_message(chat_id=chanel,text=f"""🤖 ПРИВЕТСТВУЕМ НОВЫХ УЧАСТНИКОВ!
    
    Добро пожаловать в сообщество разработчиков Telegram-ботов!
    
    ✨ **Здесь вы найдёте:**
    • Готовые решения на Python + aiogram
    • Работу с базами данных (SQLite/PostgreSQL)
    • Создание Mini Apps и веб-интерфейсов
    • Примеры middleware, FSM, архитектуры
    • Ответы на вопросы по разработке
    
    💡 **Полезно знать:**
    • Основной бот: @YourBotName
    • GitHub с примерами: [ссылка]
    • FAQ: /faq в боте
    
    🎓 **Для новичков:**
    1. Начните с /start в нашем боте
    2. Изучите базовые примеры
    3. Задавайте вопросы — нет глупых вопросов!
    
    🚀 **Давайте создавать крутые проекты вместе!**
    
    Напишите в комментариях, над каким ботом работаете сейчас 👇""",parse_mode="Markdown")
    await message.answer("Ваше сообщение отправлено!")


