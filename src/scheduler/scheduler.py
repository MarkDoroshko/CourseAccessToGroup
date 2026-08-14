"""Пауза между сообщениями обхода — держим лимит ~20 сообщений/сек, как в рассылке админа."""
from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from loguru import logger

from src.database.dao.user_dao import UserDao
from src.settings import settings


class Scheduler:
    def __init__(self, bot: Bot, timezone: str = settings.TIMEZONE) -> None:
        self._bot = bot
        self._scheduler = AsyncIOScheduler(timezone=timezone)
        self._register_jobs()

    def start(self) -> None:
        self._scheduler.start()
        logger.info("Планировщик запущен, задач: {}", len(self._scheduler.get_jobs()))

    def shutdown(self) -> None:
        if self._scheduler.running:
            self._scheduler.shutdown(wait=False)
            logger.info("Планировщик остановлен")

    def _register_jobs(self) -> None:
        self._scheduler.add_job(self._mailing, trigger="cron", hour=13, minute=33)

    # ------------------------------------------------------------------ #
    # Задачи                                                             #
    # ------------------------------------------------------------------ #

    async def _mailing(self) -> None:
        users = await UserDao.get_all()

        for user in users:
            try:
                await self._bot.send_message(chat_id=user.telegram_id, text="Test mailing!")
            except Exception as e:
                logger.error(f"Ошибка при отправке рассылки: {e}")
