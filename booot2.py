import sqlite3
import csv
import json
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

token = "8530414890:AAHZeQKYOAmGkSpC2_4lXqYAly4JMpUuq4A"


class UserForm(StatesGroup):
    name = State()
    surname = State()
    age = State()


conn = sqlite3.connect('users.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    surname TEXT,
    age INTEGER)''')
conn.commit()

bot = Bot(token=token)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await message.answer('Введите имя:')
    await state.set_state(UserForm.name)


@dp.message(UserForm.name)
async def name_step(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer('Введите фамилию:')
    await state.set_state(UserForm.surname)


@dp.message(UserForm.surname)
async def surname_step(message: Message, state: FSMContext):
    await state.update_data(surname=message.text)
    await message.answer('Введите возраст:')
    await state.set_state(UserForm.age)


@dp.message(UserForm.age)
async def age_step(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer('Возраст должен быть числом')
        return

    await state.update_data(age=int(message.text))
    data = await state.get_data()

    cursor.execute(
        'INSERT INTO users (name, surname, age) VALUES (?, ?, ?)',
        (data['name'], data['surname'], data['age'])
    )
    conn.commit()

    with open('users.csv', 'a', newline="", encoding='utf-8') as f:
        csv.writer(f).writerow([data['name'], data['surname'], data['age']])

    try:
        with open('users.json', 'r', encoding='utf-8') as f:
            users = json.load(f)
    except FileNotFoundError:
        users = []

    users.append(data)

    with open('users.json', 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

    await message.answer('Данные сохранены')
    await state.clear()


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())