from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Актуальный курс")],
        [KeyboardButton(text="Конвертировать")]
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите пункт меню"
)

catalog = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="UAH → PLN", callback_data="UAH_PLN"),InlineKeyboardButton(text="PLN → UAH", callback_data="PLN_UAH")],
        [InlineKeyboardButton(text="UAH → USD", callback_data="UAH_USD"),InlineKeyboardButton(text="USD → UAH", callback_data="USD_UAH")],
        [InlineKeyboardButton(text="UAH → EUR", callback_data="UAH_EUR"),InlineKeyboardButton(text="EUR → UAH", callback_data="EUR_UAH")]
    ]
)
