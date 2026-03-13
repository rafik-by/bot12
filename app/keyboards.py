from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

main = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Жизнь")],
        [KeyboardButton(text="Смэрть")],
        [KeyboardButton(text="Рай")],
        [KeyboardButton(text="Дом"), KeyboardButton(text="F")],
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите пункт меню",
)


life = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="крутая", callback_data="cool")],
        [InlineKeyboardButton(text="скучная", callback_data="sad")],
        [InlineKeyboardButton(text="50/50", callback_data="so so")],
    ]
)

death = InlineKeyboardMarkup(
    inline_keyboard=[[InlineKeyboardButton(text = 'долгая', callback_data= 'long' )],
                     [InlineKeyboardButton(text = 'мучительная', callback_data= 'painful')],
                     [InlineKeyboardButton(text = 'от старости', callback_data='oldest')]]
)
number = ReplyKeyboardMarkup(keyboard = 
                             [[KeyboardButton(text = 'Отправить номер',
                                              request_contact = True)]],
                                          resize_keyboard = True)