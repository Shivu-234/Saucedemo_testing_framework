from xlrd import *
import pytest


wb=open_workbook('test_data/loginDetails.xlsx')
sheet=wb.sheet_by_name('Sheet1')

@pytest.mark.skip
def read_second_row():
    row=sheet.row_values(1)
    un=row[1]
    psw=row[2]
    return un,psw

def third_row():
    row=sheet.row_values(2)
    un1=row[1]
    psw1=row[2]
    return un1,psw1