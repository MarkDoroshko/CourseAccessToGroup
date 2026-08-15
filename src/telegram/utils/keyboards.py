from aiogram.enums import ButtonStyle
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from src.res import ButtonTexts
from src.settings import settings
from src.telegram.factories import MarkupFactory
from src.database import Tariff
from src.telegram.utils import SelectTariffCallback, MenuCallback, ProcessingReceiptCallback


def inline_go_to_group() -> InlineKeyboardMarkup:
    return MarkupFactory.inline_markup(
        buttons=[
            InlineKeyboardButton(text=ButtonTexts.GO_TO_GROUP, style=ButtonStyle.SUCCESS, url=settings.LINK_GROUP)
        ]
    )


def inline_tariffs(tariffs: list[Tariff]) -> InlineKeyboardMarkup:
    return MarkupFactory.inline_markup(
        buttons=[
            InlineKeyboardButton(text=tariff.title, callback_data=SelectTariffCallback(tariff_id=tariff.id).pack())
            for tariff in tariffs
        ]
    )


def inline_payment() -> InlineKeyboardMarkup:
    return MarkupFactory.inline_markup(
        buttons=[
            InlineKeyboardButton(text=ButtonTexts.PAYMENT, style=ButtonStyle.PRIMARY, url=settings.PAYMENT_URL),
            InlineKeyboardButton(text=ButtonTexts.CANCEL, callback_data=MenuCallback(action="cancel").pack())
        ]
    )


def inline_confirm_receipt(payment_id: int) -> InlineKeyboardMarkup:
    return MarkupFactory.inline_markup(
        buttons=[
            InlineKeyboardButton(
                text=ButtonTexts.CONFIRM_RECEIPT,
                callback_data=ProcessingReceiptCallback(action="confirm", payment_id=payment_id).pack(),
            ),
            InlineKeyboardButton(
                text=ButtonTexts.REJECT_RECEIPT,
                callback_data=ProcessingReceiptCallback(action="reject", payment_id=payment_id).pack(),
            )
        ],
        adjust=1,
    )


def inline_processed_receipt(action: str) -> InlineKeyboardMarkup:
    noop_callback_data = ProcessingReceiptCallback(action="noop").pack()

    return MarkupFactory.inline_markup(
        buttons=[
            InlineKeyboardButton(
                text=ButtonTexts.CONFIRM_RECEIPT,
                callback_data=noop_callback_data,
                style=ButtonStyle.SUCCESS if action == "confirm" else None,
            ),
            InlineKeyboardButton(
                text=ButtonTexts.REJECT_RECEIPT,
                callback_data=noop_callback_data,
                style=ButtonStyle.DANGER if action == "reject" else None,
            ),
        ],
        adjust=1,
    )
