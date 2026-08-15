from aiogram import Router, F, Bot
from aiogram.types import CallbackQuery

from src.res import Texts
from src.settings import settings
from src.database import Payment, PaymentDao, UserDao
from src.telegram.utils import ProcessingReceiptCallback, inline_go_to_group, inline_processed_receipt

router: Router = Router(name="admin")


@router.callback_query(ProcessingReceiptCallback.filter(F.action == "noop"))
async def handle_noop_receipt(call: CallbackQuery) -> None:
    await call.answer()


@router.callback_query(ProcessingReceiptCallback.filter(F.action == "confirm"))
async def handle_confirm_receipt(call: CallbackQuery, callback_data: ProcessingReceiptCallback, bot: Bot) -> None:
    await call.answer()

    payment: Payment | None = await PaymentDao.get_by_id(callback_data.payment_id)
    if payment is None:
        return

    await PaymentDao.confirm(payment, call.from_user.id)

    user = payment.user
    await UserDao.activate_subscription(user, payment.tariff)

    # Разбан пользователя
    await bot.unban_chat_member(
        chat_id=settings.ID_GROUP,
        user_id=user.telegram_id,
        only_if_banned=True
    )

    await bot.send_message(
        chat_id=user.telegram_id,
        text=Texts.TARIFF_ACTIVATED,
        reply_markup=inline_go_to_group()
    )

    await call.message.edit_reply_markup(reply_markup=inline_processed_receipt("confirm"))


@router.callback_query(ProcessingReceiptCallback.filter(F.action == "reject"))
async def handle_reject_receipt(call: CallbackQuery, callback_data: ProcessingReceiptCallback, bot: Bot) -> None:
    await call.answer()

    payment: Payment | None = await PaymentDao.get_by_id(callback_data.payment_id)
    if payment is None:
        return

    await PaymentDao.reject(payment, call.from_user.id)

    user = payment.user
    await UserDao.set_selected_tariff(user, None)

    await bot.send_message(
        chat_id=user.telegram_id,
        text=Texts.TARIFF_REJECTED
    )

    await call.message.edit_reply_markup(reply_markup=inline_processed_receipt("reject"))
