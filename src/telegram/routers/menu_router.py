from aiogram import Router, Bot, F
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from src.database import PaymentDao, User, Tariff, TariffDao, UserDao, Payment
from src.res import Texts
from src.settings import settings
from src.telegram.utils import inline_go_to_group, inline_tariffs, SelectTariffCallback, MenuCallback, inline_payment, \
    ReceiptState, inline_confirm_receipt

router: Router = Router(name="menu")


@router.message(Command("start"))
async def handle_start_command(message: Message, state: FSMContext, user: User, bot: Bot) -> None:
    await state.clear()

    if await PaymentDao.get_pending_for_user(user) is not None:
        # Есть активная заявка на вступление, ожидается действие администратора.
        await message.answer(text=Texts.WAIT_ADMIN_CONFIRMATION)
        return

    user_in_group: bool = await _check_user_in_group(bot, user)

    if user_in_group:
        # Пользователь физически в группе, сообщаем ему об этом.
        await message.answer(text=Texts.YOU_IN_GROUP)
        return

    if user.in_group:
        # Оплата подтверждена (тариф активен), но пользователь ещё не перешёл по ссылке в группу.
        await message.answer(
            text=Texts.ACTIVE_TARIFF_JOIN_GROUP,
            reply_markup=inline_go_to_group(),
        )
        return

    # Пользователь без активной подписки, предлагаем выбрать тариф.
    active_tariffs: list[Tariff] = await TariffDao.get_active()
    await message.answer(text=Texts.START, reply_markup=inline_tariffs(active_tariffs))


@router.callback_query(MenuCallback.filter(F.action == "cancel"))
async def handle_cancel(call: CallbackQuery, user: User, state: FSMContext, bot: Bot) -> None:
    await call.answer()

    await UserDao.set_selected_tariff(user, None)
    await call.message.delete()

    await handle_start_command(message=call.message, state=state, user=user, bot=bot)


@router.callback_query(SelectTariffCallback.filter())
async def handle_select_tariff(call: CallbackQuery, user: User, callback_data: SelectTariffCallback,
                               state: FSMContext) -> None:
    await call.answer()

    tariff: Tariff | None = await TariffDao.get_by_id(callback_data.tariff_id)
    if tariff is None:
        return

    await call.message.edit_text(text=Texts.BUY_TARIFF.format(cost=tariff.cost), reply_markup=inline_payment())

    await UserDao.set_selected_tariff(user, tariff)
    await state.set_state(ReceiptState.waiting_receipt_by_payment)


@router.message(ReceiptState.waiting_receipt_by_payment, F.photo)
async def handle_photo_receipt(message: Message, user: User, bot: Bot) -> None:
    if not (message.photo[-1] and user.tariff_selected):
        return

    tariff: Tariff = user.tariff_selected
    file_id = message.photo[-1].file_id

    payment: Payment = await PaymentDao.create_pending(user, tariff, file_id)

    await message.answer(text=Texts.WAIT_ADMIN_CONFIRMATION)

    await bot.send_photo(
        chat_id=settings.ADMIN_ID,
        photo=file_id,
        caption=Texts.CONFIRM_RECEIPT.format(
            username=user.username if user.username else "???",
            telegram_id=user.telegram_id,
            title_tariff=tariff.title,
        ),
        reply_markup=inline_confirm_receipt(payment.id)
    )


async def _check_user_in_group(bot: Bot, user: User) -> bool:
    try:
        chat_member = await bot.get_chat_member(chat_id=settings.ID_GROUP, user_id=user.telegram_id)
        return chat_member.status not in ("left", "kicked")
    except TelegramBadRequest:
        return False
