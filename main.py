import asyncio

from aiogram import Bot
from aiogram.client.session.aiohttp import AiohttpSession

session = AiohttpSession(proxy="socks5://Q8xMJwBZiC:Xetz6xAjqF@78.17.28.109:18879")
bot = Bot(token="8877001544:AAHbgmyNZuOYoyaFX89KInjwKPs-z-sy6ZA", session=session)

async def main():
    await bot.send_message(chat_id=2067289122, text="Hello!")
    await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())