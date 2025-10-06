import os, shutil

from decouple import config

class FolderManager:
    def __init__(self, id_chat: int):
        self.chat_folder = f"{config('FILE_PATH')}\\Data_for_parser\\{id_chat}"
        
    def create_workspace(self) -> None:    
        if os.path.isdir(self.chat_folder):
            shutil.rmtree(self.chat_folder)
        os.mkdir(self.chat_folder)

    def create_folders(self, data_params: dict[str, str]) -> None:
        os.chdir(self.chat_folder)
        for key, value in data_params.items():
            if value == "Yes":
                os.chdir(self.chat_folder)
                os.mkdir(f"{self.chat_folder}\\{key}")
    