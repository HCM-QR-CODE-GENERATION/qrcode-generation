import openpyxl
from openpyxl.utils import get_column_letter

# Create a new workbook and select the active sheet
workbook = openpyxl.Workbook()
sheet = workbook.active

# Set the header
sheet['A1'] = 'Code'

# Generate codes from cps-f00001 to cps-f50000
for i in range(1, 50001):
    code = f'cps-f{i:05d}'
    sheet[f'A{i+1}'] = code

# Save the workbook
workbook.save('codes.xlsx')