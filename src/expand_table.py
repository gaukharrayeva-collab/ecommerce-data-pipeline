
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo

BASE_DIR = Path(__file__).resolve().parent.parent
excel_path = BASE_DIR / "data" / "raw" / "sales.xlsx"

wb = load_workbook(excel_path)
ws = wb["Продажи"]

# Определяем последнюю строку с заказом
last_row = max(
    (cell.row for cell in ws["A"]
     if cell.value is not None),
    default=2
)

# Удаляем старую структуру таблицы
# Сами данные при этом сохраняются
for name in list(ws.tables.keys()):
    del ws.tables[name]

# Убираем зеленую заливку новых столбцов
for row in ws.iter_rows(
    min_row=2,
    max_row=ws.max_row,
    min_col=8,
    max_col=12
):
    for cell in row:
        cell.fill = PatternFill()

# Создаем единую таблицу от A до L
table = Table(
    displayName="SalesTable",
    ref="A1:L1000"
)

# Стиль таблицы
table.tableStyleInfo = TableStyleInfo(
    name="TableStyleMedium2",
    showFirstColumn=False,
    showLastColumn=False,
    showRowStripes=True,
    showColumnStripes=False
)

ws.add_table(table)

# Оформляем заголовки
for cell in ws[1][:12]:
    cell.fill = PatternFill(
        "solid", fgColor="17365D"
    )
    cell.font = Font(
        bold=True, color="FFFFFF"
    )
    cell.alignment = Alignment(
        horizontal="center",
        vertical="center",
        wrap_text=True
    )

# Настраиваем ширину столбцов
widths = {
    "A": 15,
    "B": 18,
    "C": 15,
    "D": 20,
    "E": 15,
    "F": 20,
    "G": 20,
    "H": 26,
    "I": 22,
    "J": 24,
    "K": 22,
    "L": 25
}

for col, width in widths.items():
    ws.column_dimensions[col].width = width

ws.row_dimensions[1].height = 35

# Закрепляем заголовки
ws.freeze_panes = "A2"

# Скрываем линии сетки
ws.sheet_view.showGridLines = False

wb.save(excel_path)

print("Таблица успешно расширена!")
print("Все 12 столбцов объединены!")
print("Фильтры и оформление подключены!")
