import asyncio
import logging
from aiogram.types import BotCommand
from handlers import commands, echo, fsm_add_products, fsm_add_movie
from config import bot, dp
from database import db


async def on_startup():
    await db.init_db()  
    await bot.send_message(chat_id=5250327839, text="Бот включен!") 


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)
dp.include_router(router=fsm_add_movie.router_fsm)


# Эхо
dp.include_router(router=echo.router_echo)

dp.startup.register(on_startup)


async def main():
    await bot.set_my_commands([
    BotCommand(command="start", description="Запустить бота"),
    BotCommand(command="mem", description="Получить фото"),
    BotCommand(command="add_product", description="Добавить товар"),
    BotCommand(command="products", description="Список товаров"),
    BotCommand(command="add_movie", description="Добавить фильм"),
    BotCommand(command="movies", description="Список фильмов")])
    

    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
