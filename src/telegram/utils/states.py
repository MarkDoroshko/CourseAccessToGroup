from aiogram.fsm.state import StatesGroup, State


class ReceiptState(StatesGroup):
    waiting_receipt_by_payment = State()
