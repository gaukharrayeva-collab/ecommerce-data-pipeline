
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

# Путь к Excel-файлу
BASE_DIR = Path(__file__).resolve().parent.parent
excel_path = BASE_DIR / "data" / "raw" / "sales.xlsx"

# Открытие файла
wb = load_workbook(excel_path)
ws = wb["Продажи"]

# Создание профессиональной таблицы
if "SalesTable" not in ws.tables:
    table = Table(
        displayName="SalesTable",
        ref=ws.dimensions
    )

    table.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False
    )

    ws.add_table(table)

# Оформление заголовков
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF", size=12)
    cell.fill = PatternFill("solid", fgColor="17365D")
    cell.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

ws.row_dimensions[1].height = 30

# Автоматическая ширина столбцов
for column in ws.columns:
    max_length = max(
        len(str(cell.value or ""))
        for cell in column
    )

    letter = get_column_letter(column[0].column)
    ws.column_dimensions[letter].width = max(15, max_length + 5)

# Закрепление заголовков
ws.freeze_panes = "A2"

# Создание инструкции для заказчика
if "Инструкция" not in wb.sheetnames:
    guide = wb.create_sheet("Инструкция")

    instructions = [
        "ИНСТРУКЦИЯ ДЛЯ ПОЛЬЗОВАТЕЛЯ",
        "",
        "1. Откройте лист Продажи.",
        "2. Измените необходимые данные.",
        "3. Новые записи добавляйте в конец таблицы.",
        "4. Не изменяйте названия столбцов.",
        "5. Не оставляйте обязательные поля пустыми.",
        "6. Сохраните файл после внесения изменений.",
    ]

    for row, text in enumerate(instructions, 1):
        guide.cell(row=row, column=1, value=text)

    guide["A1"].font = Font(
        bold=True,
        size=16,
        color="17365D"
    )

    guide.column_dimensions["A"].width = 75

# Сохранение результата
wb.save(excel_path)

print("Excel-файл успешно оформлен!")
print("Таблица и инструкция готовы.")
