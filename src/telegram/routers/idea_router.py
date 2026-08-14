from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from loguru import logger

from src.database import Idea
from src.database.dao.idea_dao import IdeaDao
from src.database.dao.user_dao import UserDao
from src.res import Texts
from src.telegram.utils import CreateIdeaState, inline_go_to_menu, IdeaCallback, reply_cancel

router: Router = Router(name="idea")


@router.callback_query(IdeaCallback.filter(F.action == "view"))
async def handle_view_ideas(call: CallbackQuery) -> None:
    await call.answer()

    ideas = await IdeaDao.gel_all()

    await call.message.edit_text(text=_format_ideas_text(ideas), reply_markup=inline_go_to_menu())


@router.callback_query(IdeaCallback.filter(F.action == "create"))
async def handle_create_idea(call: CallbackQuery, state: FSMContext) -> None:
    await call.answer()
    await call.message.delete()

    await call.message.answer(text=Texts.ENTER_IDEA_AUTHOR, reply_markup=reply_cancel(Texts.PLACEHOLDER_ENTER_IDEA_AUTHOR))
    await state.set_state(CreateIdeaState.waiting_author_name)


@router.message(CreateIdeaState.waiting_author_name, F.text)
async def handle_author_name(message: Message, state: FSMContext) -> None:
    await state.update_data(author_name=message.text)

    await message.answer(text=Texts.ENTER_IDEA_TEXT, reply_markup=reply_cancel(Texts.PLACEHOLDER_ENTER_IDEA_TEXT))
    await state.set_state(CreateIdeaState.waiting_idea_text)


@router.message(CreateIdeaState.waiting_idea_text, F.text)
async def handle_idea_text(message: Message, state: FSMContext) -> None:
    data = await state.get_data()

    author_name: str | None = data.get("author_name")
    idea_text = message.text
    if author_name is None or idea_text is None:
        logger.warning("Author name or idea text is None!")
        await message.answer(text=Texts.SOME_ERROR)
        return

    await state.clear()

    user = await UserDao.get_or_create(telegram_id=message.from_user.id)
    await IdeaDao.create(text=idea_text, author=author_name, creator=user)

    await message.answer(text=Texts.SUCCESSFULLY_IDEA_CREATE, reply_markup=inline_go_to_menu())


def _format_ideas_text(ideas: list[Idea]) -> str:
    if not ideas: return Texts.EMPTY_IDEAS_LIST

    ideas_text = '\n'.join([f"{idea.author} — {idea.text}" for idea in ideas])
    return Texts.IDEAS_LIST.format(ideas=ideas_text)
