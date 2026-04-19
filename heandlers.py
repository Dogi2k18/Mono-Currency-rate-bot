from aiogram.filters.command import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from aiogram import F, Router
from aiogram.fsm.context import FSMContext

import keyboards as kb
from states import Convert

import json

from datetime import datetime
from zoneinfo import ZoneInfo

user = Router()

def get_rase():
    with open("rates.json", "r", encoding="utf-8") as f:
        rates = json.load(f)
    return rates


@user.message(Command('start'))
async def cmd_start(message: Message):
    await message.answer("Добро пожаловать в <b>MonoCurrencyRate</b>\n"
                         "Здесь можно узнать актуальный курс MonoBank и быстро конвертировать деньги по актуальному курсу",
                         reply_markup=kb.menu,
                         parse_mode="HTML"
                         )

@user.message(F.text == "Актуальный курс")
async def cmd_contacts(message:Message):
    rates = get_rase()
    warsaw_time = datetime.now(ZoneInfo("Europe/Warsaw"))
    await message.answer(f"Актуальный курс на {warsaw_time.strftime('%H:%M:%S')}(PL) \n\n"
                         f"<b>PLN: {rates['PLN']}</b>\n"
                         f"<b>USD: {rates['USD']}</b>\n"
                         f"<b>EUR: {rates['EUR']}</b>\n",
                         parse_mode="HTML"
                         )

@user.message(F.text == "Конвертировать")
async def cmd_convert(message:Message, state: FSMContext):
    await message.answer(
        f"Выберите способ конвертации",
        reply_markup=kb.catalog
    )

@user.callback_query(F.data.in_(["UAH_PLN", "PLN_UAH", "UAH_USD", "USD_UAH", "UAH_EUR", "EUR_UAH"]))
async def set_direction(call, state:FSMContext):
    await state.update_data(direction=call.data)

    await state.set_state(Convert.waiting_amount)

    await call.message.edit_text(
        f"Выбрано: {call.data.replace('_', ' → ')}\n\nВведи сумму:"
    )

@user.message(Convert.waiting_amount)
async def get_amount(message, state: FSMContext):
    data = await state.get_data()
    direction = data.get("direction")

    rates = get_rase()  

    try:
        amount = float(message.text)
    except ValueError:
        await message.answer("Введи число")
        return

    from_cur, to_cur = direction.split("_")

    # UAH всегда = 1 (база)
    def to_uah(amount, cur):
        if cur == "UAH":
            return amount
        return amount * rates[cur]

    def from_uah(amount, cur):
        if cur == "UAH":
            return amount
        return amount / rates[cur]

    # 1) переводим в UAH
    in_uah = to_uah(amount, from_cur)

    # 2) переводим из UAH в нужную валюту
    result = from_uah(in_uah, to_cur)

    await message.answer(f"{amount} {from_cur} → {result:.2f} {to_cur}")
    

@user.message()
async def echo(message):
    await message.send_copy(chat_id=message.from_user.id)