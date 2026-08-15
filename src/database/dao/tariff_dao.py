from src.database import Tariff


class TariffDao:
    @staticmethod
    async def get_active() -> list[Tariff]:
        return await Tariff.filter(is_active=True)

    @staticmethod
    async def get_by_id(id: int) -> Tariff | None:
        return await Tariff.filter(id=id).first()