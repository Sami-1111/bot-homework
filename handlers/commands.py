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
        reply_markup=buttons.main_buttons)

    await message.answer(
        "Выберите действие:",
        reply_markup=buttons.menu_inline)

    
@router_commands.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')


@router_commands.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.png')
    await message.answer_photo(photo=photo, caption='описание')

    await bot.send_message(chat_id=5250327839, text='Кто-то нажал на /mem')
    

@router_commands.callback_query(F.data == 'mem')
async def mem_inline(call: CallbackQuery):
    photo = FSInputFile('media/image.png')
    await call.message.answer_photo(photo=photo, caption='описание')

@router_commands.message(Command('products'))
async def get_products(message: Message):
    staff = await db.get_staff_list_db()
    staff_ids = [user_id for user_id, full_name in staff]

    products = await db.get_products_db()

    for name, price, description, category, product_id, photo in products:
        if message.from_user.id in staff_ids:
            await message.answer_photo(photo=photo, 
                                    caption=f"Название - {name} \nЦена - {price} \nОписание - {description} \nКатегория - {category} \nАртикул - {product_id}", 
                                    reply_markup=buttons.product_actions(product_id=product_id))
        else: 
            await message.answer_photo(photo=photo, 
                                    caption=f"Название - {name} \nЦена - {price} \nОписание - {description} \nКатегория - {category} \nАртикул - {product_id}")


@router_commands.message(Command('staff_list'))
async def staff_list(message: Message):
    staff = await db.get_staff_list_db()
    staff_ids = [user_id for user_id, full_name in staff]

    if message.from_user.id in staff_ids:
        for user_id, full_name in staff:
            await message.answer(f'ФИО - {full_name} \nId - {user_id}')
    else: 
        await message.answer('У вас нет доступов!')





@router_commands.message(Command('menu'))
async def menu(message: Message):
    await message.answer(
        "Наши команды:\n\n"
        "/start — запуск бота\n"
        "/menu — список команд\n"
        "/mem — отправить картинку\n"
        "/add_movie — добавить фильм\n"
        "/add_product — добавить товар\n"
        "/products — список товаров\n"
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
            f"Оценка: {movie[4]}/10")


@router_commands.callback_query(F.data.startswith("delete:"))
async def ask_delete(call: CallbackQuery):
    product_id = call.data.split(":")[1]

    await call.message.answer(
        f"вы действительно хотите удалить товар с артикулом {product_id}?",
        reply_markup=buttons.delete_confirm(product_id))

    await call.answer()



@router_commands.callback_query(F.data.startswith("confirm_delete:"))
async def confirm_delete(call: CallbackQuery):
    product_id = call.data.split(":")[1]

    await db.delete_product_db(product_id)

    await call.message.answer(
        f"товар с артикулом {product_id} удалён.")

    await call.answer()



@router_commands.callback_query(F.data == "cancel_delete")
async def cancel_delete(call: CallbackQuery):
    await call.message.answer("удаление отменено.")

    await call.answer()


