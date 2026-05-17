from aiogram.fsm.state import StatesGroup, State


class CheckWeather(StatesGroup):
    input_city = State()
    choice_city = State()
    choice_time = State()
    other_time = State()

class Wishes(StatesGroup):
    input_wishes = State()



