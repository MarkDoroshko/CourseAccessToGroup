from src.database import User


class UserDao:
    @staticmethod
    async def get_or_create(telegram_id: int, username: str | None = None, full_name: str | None = None) -> User:
        user = await User.filter(telegram_id=telegram_id).first()

        if user is None:
            return await User.create(telegram_id=telegram_id, username=username, full_name=full_name)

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
    async def get_all() -> list[User]:
        return await User.all()
