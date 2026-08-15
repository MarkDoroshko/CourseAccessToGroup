from datetime import datetime

from src.database import SubscriptionHistory, Tariff, User


class SubscriptionHistoryDao:
    @staticmethod
    async def archive(user: User, tariff: Tariff | None, started_at: datetime, ended_at: datetime) -> SubscriptionHistory:
        return await SubscriptionHistory.create(
            user=user,
            tariff=tariff,
            started_at=started_at,
            ended_at=ended_at
        )
