
from openpyxl import load_workbook


class ExcelReader:

    @staticmethod
    def get_login_credentials(file_path):
        workbook = load_workbook(file_path)
        sheet = workbook.active

        credentials = {
            "user_id": sheet["B1"].value,
            "password": sheet["B2"].value
        }

        workbook.close()
        return credentials
