from aiogram.fsm.state import StatesGroup, State


class UserStatements(StatesGroup):
    photos = State()
    voice_messages = State()