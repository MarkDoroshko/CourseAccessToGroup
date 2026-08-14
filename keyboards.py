from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def inline_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="View ideas", callback_data="view_ideas")],
            [InlineKeyboardButton(text="Create Idea", callback_data="create_idea")]
        ]
    )