from datetime import timedelta, datetime

from tortoise.timezone import now

from src.settings import settings
from src.database import User, Tariff


class UserDao:
    @staticmethod
    async def get_or_create(telegram_id: int, username: str | None = None, full_name: str | None = None) -> User:
        user = await User.filter(telegram_id=telegram_id).select_related("tariff_selected", "active_tariff").first()

        if user is None:
            return await User.create(
                telegram_id=telegram_id,
                username=username,
                full_name=full_name,
                is_admin=telegram_id == settings.ADMIN_ID
            )

        changed: list[str] = []
        if user.username != username:
            user.username = username
            changed.append("username")
        if user.full_name != full_name:
            user.full_name = full_name
            changed.append("full_name")

        if changed:
            await user.save(update_fields=changed)

        return user

    @staticmethod
    async def set_selected_tariff(user: User, tariff: Tariff | None) -> User:
        user.tariff_selected = tariff  # type: ignore[assignment]
        await user.save(update_fields=["tariff_selected_id"])
        return user

    @staticmethod
    async def activate_subscription(user: User, tariff: Tariff) -> User:
        start = now()

        user.subscription_started_at = start
        user.subscription_ends_at = start + timedelta(days=tariff.duration_days)
        user.in_group = True
        user.tariff_selected = None  # type: ignore[assignment]
        user.active_tariff = tariff  # type: ignore[assignment]
        await user.save(
            update_fields=[
                "subscription_started_at",
                "subscription_ends_at",
                "in_group",
                "tariff_selected_id",
                "active_tariff_id",
            ]
        )
        return user

    @staticmethod
    async def end_subscription(user: User) -> User:
        user.subscription_started_at = None
        user.subscription_ends_at = None
        user.in_group = False
        user.active_tariff = None  # type: ignore[assignment]
        await user.save(
            update_fields=["subscription_started_at", "subscription_ends_at", "in_group", "active_tariff_id"]
        )
        return user

    @staticmethod
    async def get_expired(as_of: datetime | None = None) -> list[User]:
        return (
            await User.filter(subscription_ends_at__lte=as_of or now(), in_group=True)
            .select_related("active_tariff")
        )
