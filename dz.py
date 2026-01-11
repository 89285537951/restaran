# import asyncio
# from aiogram import Bot, Dispatcher, F
# from aiogram.types import (
#     Message,
#     ReplyKeyboardMarkup,
#     KeyboardButton,
#     InlineKeyboardMarkup,
#     InlineKeyboardButton,
#     CallbackQuery
# )
# from aiogram.filters import Command
# from aiogram.fsm.context import FSMContext
# from aiogram.fsm.state import State, StatesGroup
# from aiogram.fsm.storage.memory import MemoryStorage
#
# TOKEN = "8530414890:AAHZeQKYOAmGkSpC2_4lXqYAly4JMpUuq4A"
#
# bot = Bot(token=TOKEN)
# dp = Dispatcher(storage=MemoryStorage())
#
# # ---------------- FSM ----------------
#
# class BookingState(StatesGroup):
#     date = State()
#     time = State()
#     guests = State()
#     place = State()
#     confirm = State()
#
# # ---------------- КНОПКИ ----------------
#
# def yes_no_kb():
#     return ReplyKeyboardMarkup(
#         keyboard=[
#             [KeyboardButton(text="Да"), KeyboardButton(text="Нет")]
#         ],
#         resize_keyboard=True
#     )
#
# def confirm_kb():
#     return InlineKeyboardMarkup(
#         inline_keyboard=[
#             [InlineKeyboardButton(text="Подтвердить", callback_data="confirm")],
#             [InlineKeyboardButton(text="Отмена", callback_data="cancel")]
#         ]
#     )
#
# # ---------------- ХРАНИЛИЩЕ (временно) ----------------
#
# BOOKINGS = []
#
# # ---------------- КОМАНДЫ ----------------
#
# @dp.message(Command("start"))
# async def start(message: Message):
#     await message.answer(
#         "Здравствуйте!\n"
#         "Я бот для бронирования столиков.\n\n"
#         "Команда /book — начать бронирование."
#     )
#
# @dp.message(Command("book"))
# async def book(message: Message, state: FSMContext):
#     await message.answer("Введите дату бронирования (например: 2026-01-10):")
#     await state.set_state(BookingState.date)
#
# # ---------------- FSM ШАГИ ----------------
#
# @dp.message(BookingState.date)
# async def get_date(message: Message, state: FSMContext):
#     await state.update_data(date=message.text)
#     await message.answer("Введите время (например: 18:00):")
#     await state.set_state(BookingState.time)
#
# @dp.message(BookingState.time)
# async def get_time(message: Message, state: FSMContext):
#     await state.update_data(time=message.text)
#     await message.answer("Сколько гостей будет?")
#     await state.set_state(BookingState.guests)
#
# @dp.message(BookingState.guests)
# async def get_guests(message: Message, state: FSMContext):
#     if not message.text.isdigit():
#         await message.answer("Введите число.")
#         return
#
#     await state.update_data(guests=int(message.text))
#     await message.answer(
#         "Хотите столик у окна?",
#         reply_markup=yes_no_kb()
#     )
#     await state.set_state(BookingState.place)
#
# @dp.message(BookingState.place)
# async def get_place(message: Message, state: FSMContext):
#     if message.text not in ["Да", "Нет"]:
#         await message.answer("Выберите вариант кнопкой.")
#         return
#
#     await state.update_data(place=message.text)
#     data = await state.get_data()
#
#     text = (
#         "Проверьте данные бронирования:\n\n"
#         f"Дата: {data['date']}\n"
#         f"Время: {data['time']}\n"
#         f"Гости: {data['guests']}\n"
#         f"У окна: {data['place']}"
#     )
#
#     await message.answer(text, reply_markup=confirm_kb())
#     await state.set_state(BookingState.confirm)
#
# # ---------------- INLINE ----------------
#
# @dp.callback_query(F.data == "confirm")
# async def confirm(callback: CallbackQuery, state: FSMContext):
#     data = await state.get_data()
#
#     BOOKINGS.append({
#         "user_id": callback.from_user.id,
#         **data
#     })
#
#     await callback.message.answer(
#         "Бронирование подтверждено ✅\n"
#         "Спасибо!"
#     )
#     await state.clear()
#     await callback.answer()
#
# @dp.callback_query(F.data == "cancel")
# async def cancel(callback: CallbackQuery, state: FSMContext):
#     await callback.message.answer("Бронирование отменено ❌")
#     await state.clear()
#     await callback.answer()
#
# # ---------------- ЗАПУСК ----------------
#
# async def main():
#     await dp.start_polling(bot)
#
# if __name__ == "__main__":
#     asyncio.run(main())
