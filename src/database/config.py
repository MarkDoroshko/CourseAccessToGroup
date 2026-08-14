from tortoise import Tortoise
from loguru import logger

from src.settings import settings

TORTOISE_CONFIG: dict = {
    "connections": {
        "default": settings.database_url,
    },
    "apps": {
        "models": {
            "models": ["src.database.models"],
            "default_connection": "default",
        },
    },
    "use_tz": True,
    "timezone": settings.TIMEZONE,
}


async def init_db() -> None:
    await Tortoise.init(config=TORTOISE_CONFIG)
    # создаёт таблицы в БД на основе моделей (CREATE TABLE), если их ещё нет.
    await Tortoise.generate_schemas(safe=True)
    logger.info("База данных инициализирована")


async def close_db() -> None:
    await Tortoise.close_connections()
    logger.info("Соединения с базой данных закрыты")
