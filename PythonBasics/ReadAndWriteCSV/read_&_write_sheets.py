# We can read and write the sheets in python.
# To do that we need to import one new package openpyxl. This package will help us to perform actions on sheets.

import openpyxl


book = openpyxl.load_workbook("/Users/harsha/Downloads/My Sheet.xlsx")
sheet = book.active
cell = sheet.cell(row=2, column=2)
print(cell.value)

