import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.types import BotCommand
import random
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import Message
from dotenv import load_dotenv
import os
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from Keyboard import main_keyboard
from Keyboard import winline_keyboard
from aiogram.types import CallbackQuery
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
load_dotenv()

dp = Dispatcher(storage=MemoryStorage())

tg_bot_token = os.getenv("TG_BOT_TOKEN")

class States(StatesGroup):
    waiting_number_one = State()
    waiting_number_two = State()



async def main():
    bot = Bot(token=tg_bot_token)
    await dp.start_polling(bot)


@dp.message(F.text=="/start")
async def cmd_start(message: Message):
    await message.answer("Добро пожаловать в бота", reply_markup=main_keyboard)

@dp.callback_query(F.data == "btn1")
async def handle_btn1(callback: CallbackQuery):
    await callback.answer("Нажато Подменю1")
    await callback.message.answer("Зафиксировано нажатие на кнопку Подменю_1", reply_markup=winline_keyboard)

@dp.callback_query(F.data=='btn3')
async def handle_btn3(callback: CallbackQuery, state: FSMContext):

    await callback.answer("Нажато СЛОЖИТЬ")
    await callback.message.answer("Введите число")
    await state.set_state(States.waiting_number_one)

@dp.callback.query(States.waiting_number_one)
async def handle_btn3(callback: CallbackQuery, state: FSMContext):

    await callback.message.answer("Введите 2 число")

    await state.set_state(States.waiting_number_two)

    await state.update_data(first=callback.message.text)

@dp.callback_query(States.waiting_number_two)
async def process_age(callback: CallbackQuery, state: FSMContext):

    temp_data = await state.get_data()
    print(temp_data["first"])

    await callback.message.answer(temp_data["first"] + callback.message.text)

    await state.clear()  

@dp.callback_query(F.data=="pod3")
async def pod3(callback: CallbackQuery):
    await callback.message("Нажато Главное меню")
    await callback.message.answer("Главное меню",reply_markup=main_keyboard)

if __name__ == "__main__":
    asyncio.run(main())

