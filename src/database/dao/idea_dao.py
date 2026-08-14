from src.database import User, Idea


class IdeaDao:
    @staticmethod
    async def create(text: str, author: str, creator: User) -> Idea:
        return await Idea.create(text=text, author=author, creator=creator)

    @staticmethod
    async def gel_all() -> list[Idea]:
        return await Idea.all().select_related("creator").order_by("-created_at")