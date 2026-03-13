import json
import re
from tkinter import *
from tkinter import ttk

from requests import get

from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT


class ModApi(Tk):
    def __init__(self):
        super().__init__()

        self.test_case_file = "ТестКейс.docx"

        # получить api
        self.api_url = 'http://prb.sylas.ru/TransferSimulator/fullName'
        # конфигурация окна
        self.title("Валидация данных")
        self.geometry("500x250")
        self.data_api = ttk.Frame(self)
        self.data_api.pack(anchor="center", fill = X, padx = 10, pady = 10)
        self.data_button = ttk.Button(self.data_api,text='Получить данные',command=self.get_fullname)
        self.data_button.grid(sticky=NSEW, row = 0, column =0, ipadx=50, ipady=6, padx=4, pady=4)
        self.data_fullname = ttk.Label(self.data_api, text='Text')
        self.data_fullname.grid(sticky=E,row = 0, column =1, ipadx=6, ipady=6, padx=4, pady=4)

        # Валидация
        self.validate = ttk.Frame(self)
        self.validate.pack(anchor="center", fill = X, padx = 10, pady = 10)
        self.validate_button = ttk.Button(self.validate, text='Отправить результат теста',command=lambda: self.validate_fullname_button(self.fullname) )
        self.validate_button.grid(sticky=NSEW, row=0, column=0, ipadx=50, ipady=6, padx=4, pady=4)
        self.validate_fullname = ttk.Label(self.validate)
        self.validate_fullname.grid(sticky=E, row=0, column=1, ipadx=6, ipady=6, padx=4, pady=4)
        self.fullname = ''
    def get_fullname(self):
        response = get(self.api_url,{'key':'value'})

        print(response.json())
        fullname = response.json()['value']
        self.data_fullname['text'] = fullname
        self.fullname = fullname



    def validate_fullname_button(self, fullname):
        ## Проверка на допусимые символы
        #переменная для регулярного вырожения
        pattern = r'^[а-яА-ЯёЁ]+\s[а-яА-ЯёЁ]+\s[а-яА-ЯёЁ]+$'
        if re.fullmatch(pattern,fullname):
            self.validate_fullname['text'] = 'Валидация прошла успешно'
            self.save_test_result(fullname,"Успешно")
            return True
        else:
            self.validate_fullname['text'] = 'ФИО содержит запрещённые символы'
            fullname = self.claer_fullname(fullname,pattern)
            self.save_test_result(fullname, "Не успешно")

            print(self.clear)
            return False
    def claer_fullname(self,fullname,pattern):
        return re.sub(r'[^а-яА-ЯёЁ\s-]', '', fullname)

    def save_test_result(self, fullname, result):
        try:

            doc = Document(self.test_case_file)
            row_cells = doc.tables[0].add_row().cells
            row_cells[0].text = str(len(doc.tables[0].rows) - 1)
            row_cells[1].text = fullname
            row_cells[2].text = result


        except:
            print("Ошибка")

        for cell in row_cells:
            for paragraph in cell.paragraphs:
                paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
                run = paragraph.runs[0]
                run.font.size = Pt(11)


        doc.save(self.test_case_file)


if __name__ == "__main__":
    window = ModApi()
    window.mainloop()