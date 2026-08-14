from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def something_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Button 1", callback_data="button_1"), InlineKeyboardButton(text="Button 2", callback_data="button_2")],
            [InlineKeyboardButton(text="Button 2", callback_data="button_2")]
        ]
    )