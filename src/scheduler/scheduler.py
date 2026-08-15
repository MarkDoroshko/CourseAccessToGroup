import asyncio

from aiogram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from loguru import logger

from src.res import Texts
from src.database import UserDao, SubscriptionHistoryDao, User
from src.settings import settings

NOTIFY_DELAY = 0.05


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
        self._scheduler.add_job(self._check_subscriptions, trigger="cron", hour=13, minute=51)

    # ------------------------------------------------------------------ #
    # Задачи                                                             #
    # ------------------------------------------------------------------ #

    async def _check_subscriptions(self) -> None:
        for user in await UserDao.get_expired():
            try:
                await SubscriptionHistoryDao.archive(
                    user=user,
                    tariff=user.active_tariff,
                    started_at=user.subscription_started_at,
                    ended_at=user.subscription_ends_at
                )
            except Exception as e:
                logger.warning(f"Истечение подписки: не архивировано для {user.telegram_id} — {e}")

            await self._exclude_from_group(user)
            await UserDao.end_subscription(user)
            await self._notify(user, Texts.SUBSCRIPTION_EXPIRED)

    # ------------------------------------------------------------------ #
    # Вспомогательное                                                     #
    # ------------------------------------------------------------------ #

    async def _exclude_from_group(self, user: User) -> None:
        try:
            await self._bot.ban_chat_member(chat_id=settings.ID_GROUP, user_id=user.telegram_id)
        except Exception as error:
            logger.error(f"Истечение подписки: не исключён из группы {user.telegram_id} — {error}")

    async def _notify(self, user: User, text: str) -> None:
        if user.is_banned:
            return
        try:
            await self._bot.send_message(chat_id=user.telegram_id, text=text)
        except Exception as error:
            logger.warning(f"Уведомление не доставлено {user.telegram_id} — {error}")
        finally:
            await asyncio.sleep(NOTIFY_DELAY)
