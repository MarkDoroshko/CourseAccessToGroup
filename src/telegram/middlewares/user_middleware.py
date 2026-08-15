from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, User as TelegramUser

from src.res import Texts
from src.database import User, UserDao


class UserMiddleware(BaseMiddleware):
    async def __call__(
            self,
            handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: dict[str, Any],
    ) -> Any:
        tg_user: TelegramUser | None = data.get("event_from_user")

        if tg_user is None or tg_user.is_bot:
            return await handler(event, data)

        user: User = await UserDao.get_or_create(
            telegram_id=tg_user.id,
            username=tg_user.username,
            full_name=tg_user.full_name,
        )

        if user.is_banned:
            await self._notify_banned(event)
            return None

        data["user"] = user
        return await handler(event, data)

    @staticmethod
    async def _notify_banned(event: TelegramObject) -> None:
        message = getattr(event, "message", None) or event
        answer = getattr(message, "answer", None)

        if callable(answer):
            await answer(Texts.BANNED)
