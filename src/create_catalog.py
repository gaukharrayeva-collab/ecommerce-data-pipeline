
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.workbook.defined_name import DefinedName

# Путь к Excel-файлу
BASE_DIR = Path(__file__).resolve().parent.parent
excel_path = BASE_DIR / "data" / "raw" / "sales.xlsx"

wb = load_workbook(excel_path)
sales = wb["Продажи"]

# Создание листа справочников
if "Справочники" not in wb.sheetnames:

    catalog = wb.create_sheet("Справочники")

    catalog["A1"] = "Товары"
    catalog["B1"] = "Города"

    # Получение существующих товаров и городов
    products = sorted({
        str(row[3])
        for row in sales.iter_rows(min_row=2, values_only=True)
        if row[3] is not None
    })

    cities = sorted({
        str(row[6])
        for row in sales.iter_rows(min_row=2, values_only=True)
        if row[6] is not None
    })

    for i, product in enumerate(products, start=2):
        catalog.cell(i, 1, product)

    for i, city in enumerate(cities, start=2):
        catalog.cell(i, 2, city)

else:
    catalog = wb["Справочники"]

# Оформление справочников
catalog.sheet_view.showGridLines = False
catalog.freeze_panes = "A2"

catalog.column_dimensions["A"].width = 30
catalog.column_dimensions["B"].width = 30
catalog.column_dimensions["D"].width = 65

for cell in catalog[1][:2]:
    cell.fill = PatternFill("solid", fgColor="17365D")
    cell.font = Font(bold=True, color="FFFFFF", size=12)
    cell.alignment = Alignment(horizontal="center")

catalog.row_dimensions[1].height = 30

catalog["D1"] = "Инструкция"
catalog["D2"] = "Добавляйте новые товары в столбец A."
catalog["D3"] = "Добавляйте новые города в столбец B."
catalog["D4"] = "Не оставляйте пустые строки между значениями."
catalog["D5"] = "Сохраняйте файл после изменений."

catalog["D1"].font = Font(bold=True, color="17365D")

# Динамические диапазоны справочников
wb.defined_names.add(
    DefinedName(
        "ProductList",
        attr_text="OFFSET('Справочники'!$A$2,0,0,MAX(1,COUNTA('Справочники'!$A$2:$A$10000)),1)"
    )
)

wb.defined_names.add(
    DefinedName(
        "CityList",
        attr_text="OFFSET('Справочники'!$B$2,0,0,MAX(1,COUNTA('Справочники'!$B$2:$B$10000)),1)"
    )
)

# Удаление только старых выпадающих списков
for validation in list(sales.data_validations.dataValidation):
    if validation.type == "list":
        sales.data_validations.dataValidation.remove(validation)

# Новый список товаров
product_validation = DataValidation(
    type="list",
    formula1="=ProductList",
    allow_blank=False
)

product_validation.showErrorMessage = True
product_validation.errorStyle = "stop"
product_validation.errorTitle = "Ошибка ввода"
product_validation.error = "Выберите товар из справочника."

sales.add_data_validation(product_validation)
product_validation.add("D2:D10000")

# Новый список городов
city_validation = DataValidation(
    type="list",
    formula1="=CityList",
    allow_blank=False
)

city_validation.showErrorMessage = True
city_validation.errorStyle = "stop"
city_validation.errorTitle = "Ошибка ввода"
city_validation.error = "Выберите город из справочника."

sales.add_data_validation(city_validation)
city_validation.add("G2:G10000")

# Сохранение файла
wb.save(excel_path)

print("Справочники успешно созданы!")
print("Динамические списки настроены!")
print("Теперь заказчик может добавлять товары и города.")
