from aiogram import F, Router
from aiogram.filters import CommandStart, StateFilter
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from Keyboards import inline_user_choice

from Statements import UserStatements

from Decorators import AutoDeleteMessage

from create_bot import bot

from Parser import FolderManager, html_parser, excel_interpretate

import os

user_router = Router()


@user_router.message(CommandStart())
@AutoDeleteMessage(num_id_prew=0)
async def start_user(message: Message, state: FSMContext) -> None:
    await message.answer("""
Добро пожаловать в Телеграм Экспортер v 0.1.0!
Закиньте сюда файл для обработки

Условие: файл формата .html, полученный с функции Экспорта чата в Телеграм                        
ВНИМАНИЕ: иные файлы обработаны НЕ БУДУТ!!!
                         """)
    await state.clear()
    
    
    
@user_router.message(StateFilter(None), F.document.file_name.endswith(".html"))
@AutoDeleteMessage(num_id_prew=1)
async def export_file_pictures(message: Message, state: FSMContext) -> None:
    manager = FolderManager(message.from_user.id)
    manager.create_workspace()
    file = await bot.get_file(message.document.file_id)
    await bot.download_file(file.file_path, f"{manager.chat_folder}\\messages.html")
    await message.answer("""
Планируете обработать встречные файлы формата:
-> Картинки (.jpg, .jpeg, .png)?                         
                         """, reply_markup=inline_user_choice())
    await state.set_state(UserStatements.photos)
    
    
@user_router.callback_query(UserStatements.photos)
@AutoDeleteMessage(num_id_prew=0)
async def export_file_voices(update: CallbackQuery, state: FSMContext) -> None:
    await state.update_data(is_picture=update.data)
    await update.message.answer("""
Планируете обработать встречные файлы формата:
-> Голосовые (.ogg)?                         
                         """, reply_markup=inline_user_choice())
    await state.set_state(UserStatements.voice_messages)