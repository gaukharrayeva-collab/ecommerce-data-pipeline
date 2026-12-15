
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.worksheet.datavalidation import DataValidation

# Путь к Excel-файлу
BASE_DIR = Path(__file__).resolve().parent.parent
excel_path = BASE_DIR / "data" / "raw" / "sales.xlsx"

wb = load_workbook(excel_path)
ws = wb["Продажи"]

# Удаление предыдущих правил проверки
ws.data_validations.dataValidation.clear()

# Функция добавления проверки
def add_validation(validation, cell_range, message):
    validation.errorTitle = "Ошибка ввода"
    validation.error = message
    validation.errorStyle = "stop"
    validation.showErrorMessage = True
    validation.allowBlank = False

    ws.add_data_validation(validation)
    validation.add(cell_range)

# Проверка ID заказа и клиента
for column in ["A", "C"]:
    validation = DataValidation(
        type="whole",
        operator="greaterThan",
        formula1=0
    )

    add_validation(
        validation,
        f"{column}2:{column}10000",
        "Введите положительное целое число."
    )

# Проверка даты
date_validation = DataValidation(
    type="date",
    operator="between",
    formula1="DATE(2000,1,1)",
    formula2="DATE(2100,12,31)"
)

add_validation(
    date_validation,
    "B2:B10000",
    "Введите корректную дату."
)

# Список товаров
product_validation = DataValidation(
    type="list",
    formula1='"Laptop,Mouse,Keyboard,Monitor"'
)

add_validation(
    product_validation,
    "D2:D10000",
    "Выберите товар из списка."
)

# Проверка количества
quantity_validation = DataValidation(
    type="whole",
    operator="greaterThan",
    formula1=0
)

add_validation(
    quantity_validation,
    "E2:E10000",
    "Количество должно быть больше нуля."
)

# Проверка цены
price_validation = DataValidation(
    type="decimal",
    operator="greaterThan",
    formula1=0
)

add_validation(
    price_validation,
    "F2:F10000",
    "Цена должна быть больше нуля."
)

# Список городов
city_validation = DataValidation(
    type="list",
    formula1='"Almaty,Astana,Shymkent,Karaganda"'
)

add_validation(
    city_validation,
    "G2:G10000",
    "Выберите город из списка."
)

# Сохранение файла
wb.save(excel_path)

print("Проверка данных успешно настроена!")
print("Выпадающие списки созданы!")
print("Excel-файл готов для ввода данных!")
