from bs4 import BeautifulSoup as bs
import re

from Models.parser_model import ParserModel

import logging
from openpyxl import Workbook


def html_parser(html_file: str, ) -> list[ParserModel]:
    with open(html_file, encoding="utf8") as html:
        soup = bs(html, 'html.parser')
        section = soup.find('div', class_ = "history")
        messages = section.find_all('div', id=re.compile("^(message)\d+"))
        
        current_user: str | None = None
        data_mess: list[ParserModel] = []
        
        for item in messages:
            id = "".join([dig for dig in item['id'] if dig in "1234567890"])
            message = item.find("div", class_="body")
            
            time = message.select_one(".pull_right")
            time_ = time["title"] if time else "NULL"
            if message.find("div", class_="from_name"):
                current_user = message.find("div", class_="from_name").text.strip()
                
            text_block = message.find("div", class_="text")
            if text_block:
                text_ = text_block.text 
            elif message.select_one(".media_wrap > a"):
                text_ = message.select_one(".media_wrap > a")['href']
            else:
                text_ = "other media"
                
            data_mess.append(ParserModel(
                message_id=id,
                username=current_user,
                date_time_send=time_,
                text=text_,
            ))
        return data_mess
    
    
def excel_interpretate(data: list[ParserModel], path: str):
    wb = Workbook()
    sheet = wb.active
    sheet.title = "Данные"
    sheet.append([key for key in data[0].__dict__])
    for item in data:
        sheet.append([item.__dict__[key] for key in item.__dict__])
    wb.save(path)
    
            
    