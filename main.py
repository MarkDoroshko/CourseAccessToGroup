import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.base import BaseStorage
from aiogram.fsm.storage.memory import SimpleEventIsolation, MemoryStorage
from aiogram.fsm.storage.redis import RedisStorage
from loguru import logger

from src.logging_config import setup_logging
from src.scheduler import Scheduler
from src.settings import settings
from src.telegram.engine import BotRunner
from src.telegram.factories import BotFactory
from src.telegram.routers import ROUTERS
from src.telegram.middlewares import MIDDLEWARES


def _get_storage() -> BaseStorage:
    if not settings.redis_url:
        logger.warning("REDIS_HOST не задан — состояния FSM хранятся в памяти")
        return MemoryStorage()

    logger.info("FSM storage: Redis ({})", settings.redis_url)
    return RedisStorage.from_url(settings.redis_url)


async def main() -> None:
    bot: Bot = BotFactory(token=settings.TOKEN, proxy=settings.PROXY).create_bot()
    dp = Dispatcher(storage=_get_storage(), events_isolation=SimpleEventIsolation())

    await BotRunner(bot, dp, ROUTERS, MIDDLEWARES, Scheduler(bot)).run()


if __name__ == "__main__":
    setup_logging()

    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Бот остановлен вручную")
