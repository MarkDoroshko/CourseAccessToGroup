from aiogram import Bot, Dispatcher, F
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from keyboards import inline_menu

session = AiohttpSession(proxy="socks5://Q8xMJwBZiC:Xetz6xAjqF@78.17.28.109:18879")
bot = Bot(token="8877001544:AAHbgmyNZuOYoyaFX89KInjwKPs-z-sy6ZA", session=session)

dp = Dispatcher()

ideas: list[str] = []


@dp.message(Command("start"))
async def handle_start_command(message: Message) -> None:
    await message.answer(text="Добро пожаловать в идеи. Выбери действие:", reply_markup=inline_menu())


@dp.callback_query(F.data == "view_ideas")
async def handle_view_ideas(call: CallbackQuery) -> None:
    await call.answer()

    message = '\n'.join(ideas) if ideas else 'Нет идей'
    await call.message.answer(text=message)


@dp.callback_query(F.data == "create_idea")
async def handle_create_idea(call: CallbackQuery) -> None:
    await call.answer()

    await call.message.answer(text='Введите идею:')


@dp.message(F.text)
async def handle_idea_text(message: Message) -> None:
    ideas.append(message.text)

    await message.answer(text="Идея успешно сохранена.")


if __name__ == "__main__":
    dp.run_polling(bot)
