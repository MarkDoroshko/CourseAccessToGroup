import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import SimpleEventIsolation
from loguru import logger

from src.logging_config import setup_logging
from src.settings import settings
from src.telegram.engine import BotRunner
from src.telegram.factories import BotFactory
from src.telegram.routers import ROUTERS


async def main() -> None:
    bot: Bot = BotFactory(token=settings.TOKEN, proxy=settings.PROXY).create_bot()
    dp = Dispatcher(events_isolation=SimpleEventIsolation())

    await BotRunner(bot, dp, ROUTERS).run()


if __name__ == "__main__":
    setup_logging()

    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Бот остановлен вручную")
