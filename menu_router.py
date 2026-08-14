from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from keyboards import inline_menu

router: Router = Router(name="menu")


@router.message(Command("start"))
async def handle_start_command(message: Message) -> None:
    await message.answer(text="Добро пожаловать в идеи. Выбери действие:", reply_markup=inline_menu())


@router.callback_query(F.data == "menu")
async def handle_go_to_menu(call: CallbackQuery) -> None:
    await call.answer()

    await call.message.edit_text(text="Добро пожаловать в идеи. Выбери действие:", reply_markup=inline_menu())


@router.callback_query(F.data == "cancel")
async def handle_cancel(call: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await handle_go_to_menu(call)
