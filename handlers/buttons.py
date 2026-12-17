from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='/start'), KeyboardButton(text='/mem')],
        [KeyboardButton(text='/menu')]
    ],
    resize_keyboard=True
)


menu_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Мем', callback_data='mem')],
        [InlineKeyboardButton(text='О нас', callback_data='about')]
    ]
)


about_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='О нас', callback_data='about')]
    ]
)



def product_actions(product_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='редактировать', callback_data=f'edit:{product_id}')]
            [InlineKeyboardButton(text='Удалить',callback_data=f'delete:{product_id}') ]])


edit_fields = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='название', callback_data='field_name')],
        [InlineKeyboardButton(text='цена', callback_data='field_price')],
        [InlineKeyboardButton(text='описание', callback_data='field_description')],
        [InlineKeyboardButton(text='категория', callback_data='field_category')]  ])


def delete_confirm(product_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [ InlineKeyboardButton(text="Да, удалить",callback_data=f"confirm_delete:{product_id}" ),
                InlineKeyboardButton(text="Отмена",callback_data="cancel_delete")]])