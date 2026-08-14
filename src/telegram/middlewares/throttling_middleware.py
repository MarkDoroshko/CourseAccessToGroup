import time
from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, TelegramObject


class ThrottlingMiddleware(BaseMiddleware):
    def __init__(self, rate: float = 0.5) -> None:
        self._rate = rate
        self._last_call: dict[int, float] = {}

    async def __call__(
            self,
            handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: dict[str, Any],
    ) -> Any:
        if self._rate <= 0:
            return await handler(event, data)

        tg_user = data.get("event_from_user")
        if tg_user is None:
            return await handler(event, data)

        now = time.monotonic()
        previous = self._last_call.get(tg_user.id)

        if previous is not None and now - previous < self._rate:
            if isinstance(event, CallbackQuery):
                await event.answer("Слишком часто, подождите секунду", show_alert=False)
            return None

        self._last_call[tg_user.id] = now
        return await handler(event, data)
