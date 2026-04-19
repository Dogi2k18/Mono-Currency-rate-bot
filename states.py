from aiogram.fsm.state import StatesGroup, State


class Convert(StatesGroup):
    choosing_direction = State()
    waiting_amount = State()