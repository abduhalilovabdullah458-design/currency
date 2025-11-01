from handlers import currency_router, start_router
from aiogram.types import Message
from aiogram import Dispatcher, Bot
import asyncio

bot = Bot("8016854473:AAFCubPJI-IqbsYbPzxUEOwlcaXNyznQhfs")
dp = Dispatcher()

async def main():
    print("Bot started")
    dp.include_router(currency_router)
    dp.include_router(start_router)
    await dp.start_polling(bot)

asyncio.run(main())