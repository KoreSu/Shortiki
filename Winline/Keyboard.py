from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

main_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="📊Подменю1", callback_data="btn1"),
        InlineKeyboardButton(text="✏️Подменю2", callback_data="btn2")
    ],
    [
        InlineKeyboardButton(text="СЛОЖИТЬ", callback_data="btn3")
    ]
])

winline_keyboard = InlineKeyboardMarkup(inline_keyboard=[
  [
    InlineKeyboardButton(text='Подподменю1',callback_data="Pod1"), InlineKeyboardButton(text='Подподменю2',callback_data="Pod2"),
  ],
  [
    InlineKeyboardButton(text='Главное меню',callback_data="Pod3")
  ]
])

cancel_keyboard = InlineKeyboardMarkup(inline_keyboard=[
  [
  InlineKeyboardButton(text='ОТМЕНА',callback_data="Pod3"),
  ],

])