from aiogram.filters.callback_data import CallbackData


class MenuCallback(CallbackData, prefix="menu"):
    action: str


class SelectTariffCallback(CallbackData, prefix="select_tariff"):
    tariff_id: int


class ProcessingReceiptCallback(CallbackData, prefix="processing_receipt"):
    action: str
    payment_id: int | None = None