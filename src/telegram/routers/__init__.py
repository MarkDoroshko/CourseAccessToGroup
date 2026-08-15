from aiogram import Router

from .menu_router import router as menu
from .admin_router import router as admin

ROUTERS: tuple[Router, ...] = (menu, admin)