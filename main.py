from aiogram import Bot, Dispatcher, F
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from keyboards import something_keyboard

session = AiohttpSession(proxy="socks5://Q8xMJwBZiC:Xetz6xAjqF@78.17.28.109:18879")
bot = Bot(token="8877001544:AAHbgmyNZuOYoyaFX89KInjwKPs-z-sy6ZA", session=session)

dp = Dispatcher()


@dp.message(Command("start"))
async def handle_start_command(message: Message) -> None:
    await message.answer(text="Привет!", reply_markup=something_keyboard())


@dp.callback_query(F.data == "button_1")
async def handle_button(call: CallbackQuery) -> None:
    await call.answer()

    await call.message.answer(text="Click 1!")


@dp.callback_query(F.data == "button_2")
async def handle_button(call: CallbackQuery) -> None:
    await call.answer()

    await call.message.answer(text="Click 2!")


if __name__ == "__main__":
    dp.run_polling(bot)
