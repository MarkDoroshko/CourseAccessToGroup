from aiogram import BaseMiddleware

from .throttling_middleware import ThrottlingMiddleware
from .user_middleware import UserMiddleware
from ...settings import settings

# Порядок важен!
MIDDLEWARES: tuple[BaseMiddleware, ...] = (
    ThrottlingMiddleware(rate=settings.THROTTLE_RATE),
    UserMiddleware()
)
