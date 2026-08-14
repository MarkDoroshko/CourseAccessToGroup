from aiogram import Bot, Dispatcher, F
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from keyboards import inline_menu, inline_go_to_menu, inline_cancel
from states import CreateIdeaState

session = AiohttpSession(proxy="socks5://Q8xMJwBZiC:Xetz6xAjqF@78.17.28.109:18879")
bot = Bot(token="8877001544:AAHbgmyNZuOYoyaFX89KInjwKPs-z-sy6ZA", session=session)

dp = Dispatcher()

ideas: dict[str, str] = {}


@dp.message(Command("start"))
async def handle_start_command(message: Message) -> None:
    await message.answer(text="Добро пожаловать в идеи. Выбери действие:", reply_markup=inline_menu())


@dp.callback_query(F.data == "menu")
async def handle_go_to_menu(call: CallbackQuery) -> None:
    await call.answer()

    await call.message.edit_text(text="Добро пожаловать в идеи. Выбери действие:", reply_markup=inline_menu())


@dp.callback_query(F.data == "cancel")
async def handle_cancel(call: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await handle_go_to_menu(call)


@dp.callback_query(F.data == "view_ideas")
async def handle_view_ideas(call: CallbackQuery) -> None:
    await call.answer()

    message = '\n'.join([f"{author_name}: {idea}" for author_name, idea in ideas.items()]) if ideas else 'Нет идей'
    await call.message.edit_text(text=message, reply_markup=inline_go_to_menu())


@dp.callback_query(F.data == "create_idea")
async def handle_create_idea(call: CallbackQuery, state: FSMContext) -> None:
    await call.answer()

    await call.message.edit_text(text='Введите имя автора:', reply_markup=inline_cancel())
    await state.set_state(CreateIdeaState.waiting_author_name)


@dp.message(CreateIdeaState.waiting_author_name, F.text)
async def handle_author_name(message: Message, state: FSMContext) -> None:
    await state.update_data(author_name=message.text)

    await message.answer(text="Введите текст идеи:", reply_markup=inline_cancel())
    await state.set_state(CreateIdeaState.waiting_idea_text)


@dp.message(CreateIdeaState.waiting_idea_text, F.text)
async def handle_idea_text(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    author_name = data.get("author_name")

    await state.clear()

    ideas[author_name] = message.text

    await message.answer(text="Идея успешно сохранена.")


if __name__ == "__main__":
    dp.run_polling(bot)
