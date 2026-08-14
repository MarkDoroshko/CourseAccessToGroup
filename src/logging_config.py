import logging
import sys

from loguru import logger

LOG_LEVEL = "INFO"
LOG_FORMAT = "<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>"

NOISY_LOGGERS = ("aiogram.event",)


class _InterceptHandler(logging.Handler):
    def emit(self, record: logging.LogRecord) -> None:
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        logger.opt(exception=record.exc_info).log(level, record.getMessage())


def setup_logging() -> None:
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")  # эмодзи на Windows-консоли

    logger.remove()
    logger.add(
        sys.stderr,
        format=LOG_FORMAT,
        level=LOG_LEVEL,
        backtrace=True,
        diagnose=False,  # не печатать значения переменных в трейсбеке: там токен и пароль БД
    )
    # logger.add("bot.log", rotation="10 MB", retention="7 days", level="INFO")   <-- для логов в файл

    logging.basicConfig(handlers=[_InterceptHandler()], level=logging.INFO, force=True)
    for name in NOISY_LOGGERS:
        logging.getLogger(name).setLevel(logging.WARNING)
