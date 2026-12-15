
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

BASE_DIR = Path(__file__).resolve().parent.parent
excel_path = BASE_DIR / "data" / "raw" / "sales.xlsx"

wb = load_workbook(excel_path)
ws = wb["Справочники"]

# Перенос старой инструкции
if ws["D1"].value == "Инструкция":
    ws.move_range("D1:D5", rows=0, cols=3)

# Новые заголовки
ws["C1"] = "Цена продажи"
ws["D1"] = "Себестоимость"
ws["E1"] = "Категория"

# Демонстрационные характеристики товаров
products = {
    "Keyboard": (12000, 7000, "Аксессуары"),
    "Laptop": (450000, 320000, "Ноутбуки"),
    "Monitor": (85000, 60000, "Мониторы"),
    "Mouse": (5000, 2500, "Аксессуары"),
    "Smartphone": (250000, 180000, "Телефоны")
}

# Заполнение только пустых ячеек
for row in range(2, ws.max_row + 1):
    product = ws.cell(row, 1).value

    if product in products:
        for col, value in enumerate(products[product], start=3):
            cell = ws.cell(row, col)

            if cell.value is None:
                cell.value = value

# Оформление заголовков
for row in ws.iter_rows(min_row=1, max_row=1,
                        min_col=1, max_col=5):
    for cell in row:
        cell.fill = PatternFill("solid", fgColor="17365D")
        cell.font = Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(horizontal="center")

# Ширина столбцов
ws.column_dimensions["A"].width = 25
ws.column_dimensions["B"].width = 25
ws.column_dimensions["C"].width = 22
ws.column_dimensions["D"].width = 22
ws.column_dimensions["E"].width = 25
ws.column_dimensions["F"].width = 5
ws.column_dimensions["G"].width = 70

# Формат денежных значений
for row in range(2, 10001):
    ws.cell(row, 3).number_format = '#,##0.00'
    ws.cell(row, 4).number_format = '#,##0.00'

# Проверка цены и себестоимости
validation = DataValidation(
    type="decimal",
    operator="greaterThanOrEqual",
    formula1=0,
    allow_blank=True
)

validation.showErrorMessage = True
validation.errorStyle = "stop"
validation.errorTitle = "Ошибка"
validation.error = "Введите неотрицательное число."

ws.add_data_validation(validation)
validation.add("C2:D10000")

# Инструкция для заказчика
ws["G1"] = "Инструкция"
ws["G2"] = "Добавляйте новые товары в столбец A."
ws["G3"] = "Добавляйте новые города в столбец B."
ws["G4"] = "Указывайте цену продажи в столбце C."
ws["G5"] = "Указывайте себестоимость в столбце D."
ws["G6"] = "Указывайте категорию в столбце E."
ws["G7"] = "Не оставляйте пропуски в списках."
ws["G8"] = "Сохраняйте файл после изменений."

ws["G1"].font = Font(bold=True, color="17365D")

ws.freeze_panes = "A2"

wb.save(excel_path)

print("Справочник успешно обновлен!")
print("Цены, себестоимость и категории добавлены!")
