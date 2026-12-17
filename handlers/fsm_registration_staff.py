from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from database import db
from config import staff_code 
from aiogram.types import Message

router_staff = Router()


class RegistrationStaff(StatesGroup):
    code = State()

@router_staff.message(Command('register_staff'))
async def register_staff(message, state: FSMContext):
    check = await db.is_staff_db(user_id=message.from_user.id)
    if check:
        await message.answer('Вы уже есть в БД.')
    else:
         await message.answer('Введите код  регистрации')
         await state.set_state(RegistrationStaff.code) 



@router_staff.message(RegistrationStaff.code, F.text)
async def check_code(message: Message, state: FSMContext):
    if message.text == staff_code:
        await db.add_staff_db(user_id=message.from_user.id, full_name=message.from_user.full_name)
        await message.answer(f'успех! теперь вы сотрудник ! \nваши данные:\nid: {message.from_user.id} \nФИO: {message.from_user.full_name}')
    else:
        await message.answer('Неверный код. Попробуйте еще раз - /register_staff')

    await state.clear()





