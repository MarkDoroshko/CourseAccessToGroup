from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def inline_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="View ideas", callback_data="view_ideas")],
            [InlineKeyboardButton(text="Create Idea", callback_data="create_idea")]
        ]
    )

def inline_go_to_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="В меню", callback_data="menu")]
        ]
    )

def inline_cancel() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Отменить", callback_data="cancel")]
        ]
    )