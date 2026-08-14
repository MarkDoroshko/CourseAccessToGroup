from aiogram import Dispatcher, Bot, Router


class BotRunner:
    def __init__(
            self,
            bot: Bot,
            dp: Dispatcher,
            routers: tuple[Router, ...]
    ) -> None:
        self._bot = bot
        self._dp = dp
        self._routers = routers

    async def run(self) -> None:
        self._register_routers()

        try:
            await self._dp.start_polling(
                self._bot,
                allowed_updates=self._dp.resolve_used_update_types(),
            )
        finally:
            await self._shutdown()

    def _register_routers(self) -> None:
        self._dp.include_routers(*self._routers)

    async def _shutdown(self) -> None:
        await self._bot.session.close()
