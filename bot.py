from aiogram import Bot, Dispatcher
from config import config
import asyncio

from handlers import command
from parsing.parser import parsing_site

async def main():
    bot = Bot(config.TOKEN)
    dp = Dispatcher()

    dp.include_router(command.router) # Обработка команд /команда

    asyncio.create_task(parsing_site(bot)) # мониторинг новостей

    dp.startup.register(start_bot)
    dp.shutdown.register(stop_bot)
    await dp.start_polling(bot)

def start_bot():
    print(" 🤖 Запуск бота!")
    print(" ⏪ Для остановки нажми Ctrl+C")
    print(" ❤️ Приятного пользования!")
    print("Бот запущен")

def stop_bot():
    print("Бот выключен")



if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        ...
