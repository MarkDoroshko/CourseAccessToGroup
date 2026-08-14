from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import SimpleEventIsolation

from src.telegram.factories import BotFactory
from src.telegram.routers import ROUTERS


def main() -> None:
    bot: Bot = BotFactory(
        token="8877001544:AAHbgmyNZuOYoyaFX89KInjwKPs-z-sy6ZA",
        proxy="socks5://Q8xMJwBZiC:Xetz6xAjqF@78.17.28.109:18879"
    ).create_bot()
    dp = Dispatcher(events_isolation=SimpleEventIsolation())

    dp.include_routers(*ROUTERS)
    dp.run_polling(bot)


if __name__ == "__main__":
    main()
