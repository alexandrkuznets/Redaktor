from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def keyboard_city():
    builder = InlineKeyboardBuilder()
    builder.add(
        InlineKeyboardButton(text="Погода", callback_data="check_weather"),
                InlineKeyboardButton(text="🔔Уведомление", callback_data="notification"),
                InlineKeyboardButton(text="Пожелания", callback_data="wishes"),
    )
    builder.adjust(2, 1)

    return builder.as_markup()


def time_keyboard():
    builder = InlineKeyboardBuilder()

    builder.add(
        InlineKeyboardButton(text="07:00", callback_data="07:00"),
        InlineKeyboardButton(text="07:15", callback_data="07:15"),
        InlineKeyboardButton(text="07:30", callback_data="07:30"),
        InlineKeyboardButton(text="07:45", callback_data="07:45"),
        InlineKeyboardButton(text="Другое", callback_data="other_time")
    )
    builder.adjust(2, 2 )
    return builder.as_markup()

def yes_or_no():
    builder = InlineKeyboardBuilder()
    builder.add(
            InlineKeyboardButton(text="Да", callback_data="yes"),
            InlineKeyboardButton(text="Нет", callback_data="no")
    )
    return builder.as_markup()

