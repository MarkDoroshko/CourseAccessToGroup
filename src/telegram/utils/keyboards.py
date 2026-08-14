from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from src.telegram.utils import MenuCallback, IdeaCallback


def inline_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="View ideas", callback_data=IdeaCallback(action="view").pack())],
            [InlineKeyboardButton(text="Create Idea", callback_data=IdeaCallback(action="create").pack())]
        ]
    )

def inline_go_to_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="В меню", callback_data=MenuCallback(action="back").pack())]
        ]
    )

def inline_cancel() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Отменить", callback_data=MenuCallback(action="cancel").pack())]
        ]
    )