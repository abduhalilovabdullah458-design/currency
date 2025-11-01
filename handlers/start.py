from aiogram.filters import CommandStart
from aiogram import Router
from aiogram.types import Message
from keyboards import currencies

start_router = Router()


@start_router.message(CommandStart())
async def handle_start(message: Message):
    full_name = message.from_user.full_name

    await message.answer(f"👋🏻 Assalomu alaykum {full_name}, botga xush kelibsiz\n\n📊 Valyuta narxini olish uchun valyutani tanlang!", reply_markup=currencies)
