from aiogram.types import Message,CallbackQuery
from aiogram.filters import CommandStart,Command
from aiogram import F,Router
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.context import FSMContext


import app.keyboards as kb
import app.database.requests as rq

router = Router()

class Register(StatesGroup):
    name = State()
    age = State()
    number = State()


@router.message(CommandStart())
async def cmd_start(message:Message):
    await rq.set_user(message.from_user.id)
    await message.answer("Привет, User")


@router.message(F.text == "start")
async def cmd_start(message:Message):
    await message.answer("Дарова", reply_markup=kb.main)
    await message.reply("Ровный?")

@router.message(Command('help'))
async def cmd_help(message:Message):
    await message.answer("/start - отвечает за наличие кнопок",
                         "/help - команды",
                         sep = '\n')

@router.message(F.text == 'Жизнь')
async def nice(message:Message):
    await message.answer("Выбери свою жизнь", reply_markup=kb.life)


@router.callback_query(F.data == 'cool')
async def cool(callback:CallbackQuery):
    await callback.answer("Казуал",show_alert=True)
    await callback.message.answer("Казуал")

@router.callback_query(F.data == 'sad')
async def cool(callback:CallbackQuery):
    await callback.answer("Лох", show_alert= True)
    await callback.message.answer("Лох")

@router.callback_query(F.data == 'so so')
async def cool(callback:CallbackQuery):
    await callback.answer("Плохо", show_alert=True)
    await callback.message.answer("Плохо")

@router.message(F.text == 'Смэрть')
async def don( message:Message ):
    await message.answer("Выбери свою смэрть",reply_markup = kb.death)

@router.callback_query(F.data == "long")
async def long(callback:CallbackQuery):
    await callback.answer("ДОООООООлго", show_alert=True, cache_time= 10 )
    await callback.message.answer('Долго бб')

@router.callback_query(F.data == "painful")
async def long(callback:CallbackQuery):
    await callback.answer("Садомаза", show_alert=True, cache_time= 15 )
    await callback.message.answer('ну ок')

@router.callback_query(F.data == "oldest")
async def long(callback:CallbackQuery):
    await callback.answer("ЭЭ, так неинтересно", show_alert=True, cache_time= 1 )
    await callback.message.answer('лады')

@router.message(Command('register'))
async def register(message:Message, state: FSMContext):
    await state.set_state(Register.name)
    await message.answer('Введите ваше имя')

@router.message(Register.name)
async def register_name(message: Message, state: FSMContext):
    await state.update_data(name= message.text)
    await state.set_state(Register.age)
    await message.answer('Ввкдите ваш возраст')

@router.message(Register.age)
async def register_age(message: Message,state: FSMContext):
    await state.update_data(age = message.text)
    await state.set_state(Register.number)
    await message.answer("Введите ваш номер телефона", reply_markup=kb.number)

@router.message(Register.number)
async def register_number(message:Message,state:FSMContext):
    await state.update_data(number = message.contact.phone_number)
    data = await state.get_data()
    await message.answer(f'Ваше имя: {data['name']} \nВаш возраст: {data["age"]} \nВаш номер: {data["number"]}')
    await state.clear()