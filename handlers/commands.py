from aiogram import Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.filters import Command
from config import bot
from handlers import buttons
from database import db

router_commands = Router()

@router_commands.message(Command('start'))
async def start_handler(message: Message):
    await message.answer(
        'Привет. Что хотел?',
        reply_markup=buttons.main_buttons
    )

    await message.answer(
        "Выберите действие:",
        reply_markup=buttons.menu_inline
    )
@router_commands.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')


@router_commands.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.png')
    await message.answer_photo(photo=photo, caption='описание')

    await bot.send_message(chat_id=995712956, text='Кто-то нажал на /mem')
    

@router_commands.callback_query(F.data == 'mem')
async def mem_inline(call: CallbackQuery):
    photo = FSInputFile('media/image.png')
    await call.message.answer_photo(photo=photo, caption='описание')

@router_commands.message(Command('menu'))
async def menu(message: Message):
    await message.answer(
        "Наши команды:\n\n"
        "/start — запуск бота\n"
        "/menu — список команд\n"
        "/mem — отправить картинку\n"
        "/add_movie — добавить фильм\n"
        "/movies — список фильмов"
    )


@router_commands.callback_query(F.data == 'about')
async def about(callback: CallbackQuery):
    await callback.message.answer(
        "☕ Добро пожаловать в наше кафе!\n\n"
        "Мы предлагаем вкусный кофе, чай и другие напитки. "
        "У нас уютная атмосфера и приятное обслуживание."
    )
    await callback.answer()

@router_commands.message(Command('products'))
async def get_products(message: Message):
    products = await db.get_products_db()

    for name, price, description, category, product_id, photo in products:
        await message.answer_photo(photo=photo, 
                                   caption=f"Название - {name} \nЦена - {price} \nОписание - {description} \nКатегория - {category} \nАртикул - {product_id}", 
                                   reply_markup=buttons.product_actions(product_id=product_id))

@router_commands.message(Command("movies"))
async def show_movies(message: Message):
    movies = await db.get_movies()

    if not movies:
        await message.answer("Список фильмов пуст.")
        return

    for movie in movies:
        await message.answer(
            f"Название: {movie[1]}\n"
            f"Жанр: {movie[2]}\n"
            f"Описание: {movie[3]}\n"
            f"Оценка: {movie[4]}/10"
        )