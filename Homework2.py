from aiogram import Bot, Dispatcher, Router
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command, F
import asyncio
import logging
from decouple import config
from datetime import datetime
import random

token_bot = config("TOKEN")

bot = Bot(token=token_bot)

router = Router()

# =============== Обработчики ===============

@router.message(Command('start'))
async def start_handler(message: Message):
    await message.answer('Привет. Что хотел?')


@router.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')


@router.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.png')
    await message.answer_photo(photo=photo, caption='описание')

    await bot.send_message(chat_id=995712956, text='Кто-то нажал на /mem')


# Команда для получения текущей даты и времени
@router.message(Command('time'))
async def time_handler(message: Message):
    current_time = datetime.now().strftime('%d.%m.%Y %H:%M')
    await message.answer(f'Сейчас: {current_time}')


# Команда для получения случайного числа
@router.message(Command('random'))
async def random_handler(message: Message):
    number = random.randint(1, 100)
    await message.answer(f'Твоё случайное число: {number}')


# =============== Запуск кода ===============

async def main():
    dp = Dispatcher()
    dp.include_router(router=router)
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())