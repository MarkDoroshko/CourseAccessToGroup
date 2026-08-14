from aiogram import Dispatcher, Bot, Router, BaseMiddleware
from loguru import logger

from src.database import init_db, close_db
from src.scheduler import Scheduler

# Наблюдатели диспетчера, на которые вешаются мидлвари из MIDDLEWARES.
MIDDLEWARE_OBSERVERS = ("message", "callback_query")


class BotRunner:
    def __init__(
            self,
            bot: Bot,
            dp: Dispatcher,
            routers: tuple[Router, ...],
            middlewares: tuple[BaseMiddleware, ...] = (),
            scheduler: Scheduler | None = None
    ) -> None:
        self._bot = bot
        self._dp = dp
        self._routers = routers
        self._middlewares = middlewares
        self._scheduler = scheduler

    async def run(self) -> None:
        self._register_middlewares()
        self._register_routers()

        bot_info = await self._bot.get_me()
        logger.info("Бот @{} запущен", bot_info.username)

        try:
            await init_db()

            if self._scheduler is not None:
                self._scheduler.start()

            await self._dp.start_polling(
                self._bot,
                allowed_updates=self._dp.resolve_used_update_types(),
            )
        finally:
            await self._shutdown()

    def _register_middlewares(self) -> None:
        for middleware in self._middlewares:
            for observer_name in MIDDLEWARE_OBSERVERS:
                getattr(self._dp, observer_name).outer_middleware(middleware)

        logger.info("Подключено мидлварей: {}", len(self._middlewares))

    def _register_routers(self) -> None:
        self._dp.include_routers(*self._routers)
        logger.info(
            "Зарегистрировано роутеров: {} ({})",
            len(self._routers),
            ", ".join(router.name for router in self._routers),
        )

    async def _shutdown(self) -> None:
        if self._scheduler is not None:
            self._scheduler.shutdown()

        await close_db()
        await self._dp.storage.close()
        await self._bot.session.close()

        logger.info("Бот остановлен, ресурсы освобождены")
