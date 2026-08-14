from aiogram.fsm.state import StatesGroup, State


class CreateIdeaState(StatesGroup):
    waiting_author_name = State()
    waiting_idea_text = State()
