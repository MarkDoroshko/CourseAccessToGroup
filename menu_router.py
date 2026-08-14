from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from callback_data import MenuCallback
from keyboards import inline_menu

router: Router = Router(name="menu")


@router.message(Command("start"))
async def handle_start_command(message: Message) -> None:
    await message.answer(text="Добро пожаловать в идеи. Выбери действие:", reply_markup=inline_menu())


@router.callback_query(MenuCallback.filter(F.action == "back"))
async def handle_go_to_menu(call: CallbackQuery) -> None:
    await call.answer()

    await call.message.edit_text(text="Добро пожаловать в идеи. Выбери действие:", reply_markup=inline_menu())


@router.callback_query(MenuCallback.filter(F.action == "cancel"))
async def handle_cancel(call: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await handle_go_to_menu(call)
