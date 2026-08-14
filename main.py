import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import SimpleEventIsolation

from src.settings import settings
from src.telegram.engine import BotRunner
from src.telegram.factories import BotFactory
from src.telegram.routers import ROUTERS


async def main() -> None:
    bot: Bot = BotFactory(token=settings.TOKEN, proxy=settings.PROXY).create_bot()
    dp = Dispatcher(events_isolation=SimpleEventIsolation())

    await BotRunner(bot, dp, ROUTERS).run()


if __name__ == "__main__":
    asyncio.run(main())
