from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from src.database.dao.user_dao import UserDao
from src.res import Texts, ButtonTexts
from src.telegram.utils import MenuCallback, inline_menu

router: Router = Router(name="menu")


@router.message(Command("start"))
async def handle_start_command(message: Message, state: FSMContext) -> None:
    await state.clear()

    await UserDao.get_or_create(
        telegram_id=message.from_user.id,
        username=message.from_user.username,
        full_name=message.from_user.full_name
    )

    await message.answer(text=Texts.START, reply_markup=inline_menu())


@router.callback_query(MenuCallback.filter(F.action == "back"))
async def handle_go_to_menu(call: CallbackQuery) -> None:
    await call.answer()

    await call.message.edit_text(text=Texts.START, reply_markup=inline_menu())


@router.message(F.text == ButtonTexts.CANCEL)
async def handle_cancel(message: Message, state: FSMContext) -> None:
    await handle_start_command(message, state)
