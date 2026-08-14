from aiogram import Bot, Dispatcher, F
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.filters import Command
from aiogram.types import Message

from keyboards import something_keyboard

session = AiohttpSession(proxy="socks5://Q8xMJwBZiC:Xetz6xAjqF@78.17.28.109:18879")
bot = Bot(token="8877001544:AAHbgmyNZuOYoyaFX89KInjwKPs-z-sy6ZA", session=session)

dp = Dispatcher()


@dp.message(Command("start"))
async def handle_start_command(message: Message) -> None:
    await message.answer(text="Привет!", reply_markup=something_keyboard())


@dp.message(F.text == "Button")
async def handle_button(message: Message) -> None:
    await message.answer(text="Click!")


if __name__ == "__main__":
    dp.run_polling(bot)
