from mailbox import Message

from aiogram import Router
from aiogram.filters import CommandStart

user = Router()


@user.message(CommandStart())
async def start(mesaage: Message):
    await mesaage.answer('Привет')