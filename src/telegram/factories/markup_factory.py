from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder


class MarkupFactory:
    @staticmethod
    def inline_markup(buttons: list[InlineKeyboardButton],
                      adjust: int | list[int] | None = None) -> InlineKeyboardMarkup:
        builder = InlineKeyboardBuilder()
        builder.add(*buttons)

        if adjust is not None:
            builder.adjust(*MarkupFactory._as_pattern(adjust))

        return builder.as_markup()

    @staticmethod
    def keyboard_markup(buttons: list[KeyboardButton],
                        adjust: int | list[int] | None = None,
                        resize_keyboard: bool = True,
                        # Клавиатура автоматически скрывается после того, как пользователь нажмёт любую кнопку (исчезает после первого использования)
                        one_time_keyboard: bool = False,
                        # Текст-подсказка, который отображается в поле ввода (где обычно пишут сообщение), когда клавиатура активна.
                        placeholder: str | None = None) -> ReplyKeyboardMarkup:
        builder = ReplyKeyboardBuilder()
        builder.add(*buttons)

        if adjust is not None:
            builder.adjust(*MarkupFactory._as_pattern(adjust))

        return builder.as_markup(
            resize_keyboard=resize_keyboard,
            one_time_keyboard=one_time_keyboard,
            input_field_placeholder=placeholder,
        )

    @staticmethod
    def _as_pattern(adjust: int | list[int]) -> list[int]:
        return [adjust] if isinstance(adjust, int) else adjust
