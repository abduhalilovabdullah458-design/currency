from aiogram import Router
from aiogram.types import CallbackQuery
from functions.get_currency import get_currency
from aiogram import F
from datetime import datetime
from keyboards import update_keyboard, currencies

currency_router = Router()

@currency_router.callback_query(F.data.startswith("currency"))
async def handle_currency(callback: CallbackQuery):
    currency = callback.data.split("_")[1]
    data = await get_currency(currency=currency.upper())
    data = data[0]

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if float(data['Diff']) < 0:
        emoji = "📈"
    else:
        emoji = "📉"

    await callback.message.edit_text(f"🔰 Valyuta qisqarmatasi: {data['Ccy']}\n"
                                  f"🇺🇿 O'zbekcha nomi: {data['CcyNm_UZ']}\n"
                                  f"💰 Kurs: {data['Rate']}\n"
                                  f"{emoji} Farq: {data['Diff']}\n"
                                  f"📆 Sana: {now}", reply_markup=update_keyboard(currency))

@currency_router.callback_query(F.data.startswith("update"))
async def handle_update_currency(callback: CallbackQuery):
    currency = callback.data.split("_")[1]
    data = await get_currency(currency=currency.upper())
    data = data[0]

    if float(data['Diff']) < 0:
        emoji = "📈"
    else:
        emoji = "📉"

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    await callback.message.edit_text(f"🔰 Valyuta qisqarmatasi: {data['Ccy']}\n"
                                  f"🇺🇿 O'zbekcha nomi: {data['CcyNm_UZ']}\n"
                                  f"💰 Kurs: {data['Rate']}\n"
                                  f"{emoji} Farq: {data['Diff']}\n"
                                  f"📆 Sana: {now}", reply_markup=update_keyboard(currency))

@currency_router.callback_query(F.data == "back")
async def handle_back(callback: CallbackQuery):
    await callback.message.edit_text("💶 Valyutani tanlang: ", reply_markup=currencies)