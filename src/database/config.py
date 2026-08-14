from tortoise import Tortoise
from loguru import logger

from src.settings import settings

TORTOISE_CONFIG: dict = {
    "connections": {
        "default": settings.database_url,
    },
    "apps": {
        "models": {
            "models": ["src.database.models", "aerich.models"],
            "default_connection": "default",
        },
    },
    "use_tz": True,
    "timezone": settings.TIMEZONE,
}

# Папка миграций для приложения "models" (см. pyproject.toml → [tool.aerich]).
MIGRATIONS_LOCATION: str = "./migrations"


async def init_db() -> None:
    await Tortoise.init(config=TORTOISE_CONFIG)
    await _apply_migrations()
    logger.info("База данных инициализирована")


async def _apply_migrations(config: dict | None = None) -> list[str]:
    from aerich import Command

    command = Command(config or TORTOISE_CONFIG, app="models", location=MIGRATIONS_LOCATION)
    await command.init()
    migrated = await command.upgrade()
    if migrated:
        logger.info("Применены миграции: {}", ", ".join(migrated))
    return migrated


async def close_db() -> None:
    await Tortoise.close_connections()
    logger.info("Соединения с базой данных закрыты")
