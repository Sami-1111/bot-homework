import asyncio
import logging
from aiogram.types import BotCommand
from handlers import commands, echo, fsm_add_products,fsm_edit_products, fsm_add_movie, fsm_registration_staff
from config import bot, dp
from database import db


async def on_startup():
    await db.init_db()  
    await set_commands()
    await bot.send_message(chat_id=5250327839, text="Бот включен!") 


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)
dp.include_router(router=fsm_add_movie.router_fsm)
dp.include_router(router=fsm_edit_products.router_fsm_edit)
dp.include_router(router=fsm_registration_staff.router_staff)


# Эхо
dp.include_router(router=echo.router_echo)

dp.startup.register(on_startup)


async def  set_commands():
    commands = [
    BotCommand(command="start", description="старт бота"),
    BotCommand(command="mem", description="отправка фото"),
    BotCommand(command="add_product", description="запонение товара"),
    BotCommand(command="products", description="просмотр товара"),
    BotCommand(command="add_movie", description="Добавить фильм"),
    BotCommand(command="movies", description="Список фильмов")
    ]
    

    await bot.set_my_commands(commands)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))
