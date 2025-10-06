from datetime import datetime

from aiogram import F, Router
from aiogram.types import CallbackQuery, FSInputFile

from aiogram.fsm.context import FSMContext

from Decorators import AutoDeleteMessage

from Parser import FolderManager, html_parser, excel_interpretate

from Statements import UserStatements


parser_router = Router()


@parser_router.callback_query(UserStatements.voice_messages)
@AutoDeleteMessage(num_id_prew=0)
async def caller_parse(update: CallbackQuery, state: FSMContext):
    await state.update_data(voice_messages=update.data)
    data = await state.get_data()
    manager = FolderManager(update.from_user.id)
    manager.create_folders(data)
    await update.message.answer("Создано пространство для работы по Вашим запросам...")
    
    data = html_parser(f"{manager.chat_folder}\\messages.html")
    file_excel = f"{manager.chat_folder}\\data_file_{str(datetime.now()).replace(':', '')}.xlsx"
    
    excel_interpretate(data, file_excel)
    await update.message.answer("Обработка завершена...")
    await update.message.answer_document(FSInputFile(path=file_excel))
    