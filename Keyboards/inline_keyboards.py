from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup


def inline_user_choice() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="Да", callback_data="Yes")
    kb.button(text="Нет", callback_data="No")
    kb.adjust(2)
    return kb.as_markup(resize_keyboard=True)