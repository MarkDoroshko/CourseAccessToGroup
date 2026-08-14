from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.enums import ParseMode


class BotFactory:
    def __init__(self, token: str, proxy: str | None) -> None:
        self.__token = token
        self.__proxy = proxy

    def create_bot(self) -> Bot:
        session = AiohttpSession(proxy=self.__proxy) if self.__proxy else None

        return Bot(
            token=self.__token,
            session=session,
            default=DefaultBotProperties(
                parse_mode=ParseMode.HTML,
                link_preview_is_disabled=True
            ),
        )
