from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

currencies = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🇷🇺 Rubl", callback_data="currency_rub"),
            InlineKeyboardButton(text="🇺🇸 Dollar", callback_data="currency_usd")
        ],  
        [
            InlineKeyboardButton(text="🇯🇵 Yen", callback_data="currency_jpy"),
            InlineKeyboardButton(text="🇪🇺 Yevro", callback_data="currency_eur")
        ],        
        [
            InlineKeyboardButton(text="🇰🇼 Quvayt dinori", callback_data="currency_kwd"),
            InlineKeyboardButton(text="🇹🇷 Turkiya lirasi", callback_data="currency_try")
        ]

])

def update_keyboard(currency):
    update_keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(text="🔄 Yangilash", callback_data=f"update_{currency}")
            ],
            [
                InlineKeyboardButton(text="⬅️ Ortga", callback_data=f"back")
            ]
    ])
    return update_keyboard

