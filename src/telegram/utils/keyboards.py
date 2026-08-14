from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

from src.res import ButtonTexts
from src.telegram.factories import MarkupFactory
from src.telegram.utils import MenuCallback, IdeaCallback


def inline_menu() -> InlineKeyboardMarkup:
    return MarkupFactory.inline_markup(
        buttons=[
            InlineKeyboardButton(text=ButtonTexts.VIEW_IDEAS, callback_data=IdeaCallback(action="view").pack()),
            InlineKeyboardButton(text=ButtonTexts.CREATE_IDEA, callback_data=IdeaCallback(action="create").pack())
        ],
        adjust=1
    )


def inline_go_to_menu() -> InlineKeyboardMarkup:
    return MarkupFactory.inline_markup(
        buttons=[InlineKeyboardButton(text=ButtonTexts.GO_TO_MENU, callback_data=MenuCallback(action="back").pack())]
    )


def reply_cancel(placeholder: str | None = None) -> ReplyKeyboardMarkup:
    return MarkupFactory.keyboard_markup(
        buttons=[KeyboardButton(text=ButtonTexts.CANCEL)],
        resize_keyboard=True,
        one_time_keyboard=True,
        placeholder=placeholder
    )
