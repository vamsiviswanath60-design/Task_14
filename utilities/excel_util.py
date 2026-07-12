from openpyxl import load_workbook
from datetime import datetime


class ExcelUtil:

    def __init__(self, file_path):

        self.file_path = file_path
        self.workbook = load_workbook(file_path)
        self.sheet = self.workbook.active

    def get_row_count(self):

        return self.sheet.max_row

    def get_username(self, row):

        return self.sheet.cell(row=row, column=2).value

    def get_password(self, row):

        return self.sheet.cell(row=row, column=3).value

    def write_result(self, row, result):

        now = datetime.now()

        self.sheet.cell(row=row, column=4).value = now.strftime("%d-%m-%Y")

        self.sheet.cell(row=row, column=5).value = now.strftime("%H:%M:%S")

        self.sheet.cell(row=row, column=7).value = result

        self.workbook.save(self.file_path)