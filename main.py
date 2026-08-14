from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession

from src.telegram.routers import ROUTERS

session = AiohttpSession(proxy="socks5://Q8xMJwBZiC:Xetz6xAjqF@78.17.28.109:18879")
bot = Bot(token="8877001544:AAHbgmyNZuOYoyaFX89KInjwKPs-z-sy6ZA", session=session)

dp = Dispatcher()

if __name__ == "__main__":
    dp.include_routers(*ROUTERS)
    dp.run_polling(bot)
