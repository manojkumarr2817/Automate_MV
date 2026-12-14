import openpyxl
import pandas as pd

# 1. Load the Excel workbook and select the active sheet
file_path = "C:\\Users\\kumarrm\\Downloads\\MattressFirm_package_594852.xlsx"
wb = openpyxl.load_workbook(file_path, data_only=True)
sheet = wb.active

red_values = []


# Standard hex codes for red in Excel (ARGB format: 'FF' alpha + 'FF0000' red)
# Note: Your specific shade of red might have a different hex code
target_colors = ["FFFF0000"]
# for row in sheet.iter_rows():
#     for cell in row:
#         fill_color = cell.fill.start_color.rgb
#         print(fill_color)

# 2. Iterate through all rows and cells to check fill color
for row in sheet.iter_rows():
    for cell in row:
        fill_color = cell.fill.start_color.rgb
        if fill_color in target_colors and cell.value is not None:
            red_values.append(cell.value)

print("Collected values:", red_values)

