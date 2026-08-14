from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from src.telegram.utils import CreateIdeaState, inline_go_to_menu, IdeaCallback, reply_cancel

ideas: dict[str, str] = {}

router: Router = Router(name="idea")


@router.callback_query(IdeaCallback.filter(F.action == "view"))
async def handle_view_ideas(call: CallbackQuery) -> None:
    await call.answer()

    message = '\n'.join([f"{author_name}: {idea}" for author_name, idea in ideas.items()]) if ideas else 'Нет идей'
    await call.message.edit_text(text=message, reply_markup=inline_go_to_menu())


@router.callback_query(IdeaCallback.filter(F.action == "create"))
async def handle_create_idea(call: CallbackQuery, state: FSMContext) -> None:
    await call.answer()
    await call.message.delete()

    await call.message.answer(text='Введите имя автора:', reply_markup=reply_cancel("Иван Иванов"))
    await state.set_state(CreateIdeaState.waiting_author_name)


@router.message(CreateIdeaState.waiting_author_name, F.text)
async def handle_author_name(message: Message, state: FSMContext) -> None:
    await state.update_data(author_name=message.text)

    await message.answer(text="Введите текст идеи:", reply_markup=reply_cancel("Курс по разработке Telegram-ботов"))
    await state.set_state(CreateIdeaState.waiting_idea_text)


@router.message(CreateIdeaState.waiting_idea_text, F.text)
async def handle_idea_text(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    author_name = data.get("author_name")

    await state.clear()

    ideas[author_name] = message.text

    await message.answer(text="Идея успешно сохранена.", reply_markup=inline_go_to_menu())
