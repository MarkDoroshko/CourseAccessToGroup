from aiogram.enums import ButtonStyle
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def something_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Button")]
        ],
        resize_keyboard=True
    )