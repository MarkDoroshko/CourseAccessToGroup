from aiogram import Router

from .menu_router import router as menu
from .idea_router import router as idea

ROUTERS: tuple[Router, ...] = (menu, idea)