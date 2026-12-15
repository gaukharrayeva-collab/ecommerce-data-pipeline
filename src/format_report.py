
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side
)
from openpyxl.chart import (
    BarChart, PieChart, LineChart, Reference
)
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

BASE_DIR = Path(__file__).resolve().parent.parent
report_path = BASE_DIR / "reports" / "sales_report.xlsx"

wb = load_workbook(report_path)

NAVY = "17365D"
BLUE = "4472C4"
GREEN = "217346"
LIGHT_BLUE = "E8EFF7"
LIGHT_GREEN = "E2F0D9"
LIGHT_RED = "FCE4D6"
WHITE = "FFFFFF"

money_format = '#,##0.00" ₸"'
percent_format = '0.00"%"'

print("FORMATTING ANALYTICAL REPORT...")

# Оформление всех листов
for index, ws in enumerate(wb.worksheets):

    ws.sheet_view.showGridLines = False
    ws.freeze_panes = "A2"

    ws.sheet_properties.tabColor = NAVY
    ws.row_dimensions[1].height = 32

    # Заголовки
    for cell in ws[1]:
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.font = Font(
            name="Calibri",
            bold=True,
            color=WHITE,
            size=11
        )
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True
        )

    # Оформление строк
    for row in ws.iter_rows(min_row=2):

        for cell in row:
            cell.font = Font(
                name="Calibri",
                size=11,
                color=NAVY
            )

            cell.alignment = Alignment(
                vertical="center"
            )

            if cell.row % 2 == 0:
                cell.fill = PatternFill(
                    "solid", fgColor=LIGHT_BLUE
                )

        ws.row_dimensions[row[0].row].height = 22

    # Ширина столбцов
    for col in ws.columns:

        letter = col[0].column_letter

        length = max(
            len(str(cell.value))
            if cell.value is not None else 0
            for cell in col
        )

        ws.column_dimensions[letter].width = min(
            max(length + 5, 16), 35
        )

    # Денежные форматы
    money_headers = [
        "Цена продажи",
        "Цена из справочника",
        "Себестоимость единицы",
        "Общая себестоимость",
        "Выручка",
        "Себестоимость",
        "Валовая прибыль"
    ]

    for cell in ws[1]:

        col = cell.column

        if cell.value in money_headers:

            for row in range(2, ws.max_row + 1):
                ws.cell(row, col).number_format = money_format

        elif cell.value == "Маржинальность (%)":

            for row in range(2, ws.max_row + 1):
                ws.cell(row, col).number_format = percent_format

        elif cell.value == "Дата заказа":

            for row in range(2, ws.max_row + 1):
                ws.cell(row, col).number_format = "dd.mm.yyyy"

    # Excel-таблицы с фильтрами
    if ws.title != "Dashboard" and ws.max_row >= 2:

        for name in list(ws.tables.keys()):
            del ws.tables[name]

        last_col = get_column_letter(ws.max_column)

        table = Table(
            displayName=f"ReportTable{index}",
            ref=f"A1:{last_col}{ws.max_row}"
        )

        table.tableStyleInfo = TableStyleInfo(
            name="TableStyleMedium2",
            showRowStripes=True,
            showColumnStripes=False
        )

        ws.add_table(table)

    # Выделение прибыли и убытков
    for cell in ws[1]:

        if cell.value in [
            "Валовая прибыль",
            "Маржинальность (%)"
        ] and ws.max_row >= 2:

            letter = cell.column_letter
            cell_range = f"{letter}2:{letter}{ws.max_row}"

            ws.conditional_formatting.add(
                cell_range,
                CellIsRule(
                    operator="greaterThan",
                    formula=["0"],
                    fill=PatternFill(
                        "solid", fgColor=LIGHT_GREEN
                    )
                )
            )

            ws.conditional_formatting.add(
                cell_range,
                CellIsRule(
                    operator="lessThan",
                    formula=["0"],
                    fill=PatternFill(
                        "solid", fgColor=LIGHT_RED
                    )
                )
            )

# Главный Dashboard
dashboard = wb["Dashboard"]

dashboard.sheet_properties.tabColor = GREEN
dashboard.column_dimensions["A"].width = 35
dashboard.column_dimensions["B"].width = 25

dashboard._charts = []

for row in range(2, 10):

    dashboard.row_dimensions[row].height = 30

    dashboard[f"A{row}"].font = Font(
        bold=True,
        color=NAVY,
        size=12
    )

    dashboard[f"B{row}"].font = Font(
        bold=True,
        color=NAVY,
        size=16
    )

    dashboard[f"B{row}"].alignment = Alignment(
        horizontal="right",
        vertical="center"
    )

# Форматы KPI
for row in [2, 3, 4, 8]:
    dashboard[f"B{row}"].number_format = money_format

dashboard["B5"].number_format = percent_format

for row in [6, 7, 9]:
    dashboard[f"B{row}"].number_format = "#,##0"

# Цвет прибыли
for row in [4, 5]:

    value = dashboard[f"B{row}"].value
    positive = value >= 0

    dashboard[f"B{row}"].fill = PatternFill(
        "solid",
        fgColor=LIGHT_GREEN if positive else LIGHT_RED
    )

    dashboard[f"B{row}"].font = Font(
        bold=True,
        size=16,
        color=GREEN if positive else "C00000"
    )


# Функция создания столбчатых диаграмм
def add_bar_chart(sheet_name, title, columns, position):

    ws = wb[sheet_name]

    chart = BarChart()
    chart.type = "col"
    chart.title = title
    chart.y_axis.title = "Тенге"
    chart.style = 10
    chart.width = 24
    chart.height = 13

    for col in columns:

        data = Reference(
            ws,
            min_col=col,
            min_row=1,
            max_row=ws.max_row
        )

        chart.add_data(
            data,
            titles_from_data=True
        )

    categories = Reference(
        ws,
        min_col=1,
        min_row=2,
        max_row=ws.max_row
    )

    chart.set_categories(categories)

    dashboard.add_chart(chart, position)


# Диаграмма 1: Выручка по товарам
add_bar_chart(
    "По товарам",
    "Выручка по товарам",
    [4],
    "A12"
)

# Диаграмма 2: Прибыль по товарам
add_bar_chart(
    "По товарам",
    "Валовая прибыль по товарам",
    [6],
    "A39"
)

# Диаграмма 3: Выручка и прибыль по категориям
add_bar_chart(
    "По категориям",
    "Выручка и прибыль по категориям",
    [4, 6],
    "A66"
)

# Диаграмма 4: Выручка по городам
cities = wb["По городам"]

pie = PieChart()
pie.title = "Распределение выручки по городам"
pie.style = 10
pie.width = 24
pie.height = 13

pie.add_data(
    Reference(
        cities,
        min_col=4,
        min_row=1,
        max_row=cities.max_row
    ),
    titles_from_data=True
)

pie.set_categories(
    Reference(
        cities,
        min_col=1,
        min_row=2,
        max_row=cities.max_row
    )
)

dashboard.add_chart(pie, "A93")

# Диаграмма 5: Динамика по месяцам
months = wb["По месяцам"]

line = LineChart()
line.title = "Динамика выручки и прибыли"
line.y_axis.title = "Тенге"
line.x_axis.title = "Месяц"
line.style = 13
line.width = 24
line.height = 13

for col in [4, 6]:

    line.add_data(
        Reference(
            months,
            min_col=col,
            min_row=1,
            max_row=months.max_row
        ),
        titles_from_data=True
    )

line.set_categories(
    Reference(
        months,
        min_col=1,
        min_row=2,
        max_row=months.max_row
    )
)

for series in line.series:
    series.marker.symbol = "circle"

dashboard.add_chart(line, "A120")

# Сохранение отчета
wb.active = wb.sheetnames.index("Dashboard")
wb.save(report_path)

print("================================")
print("DASHBOARD FORMATTED SUCCESSFULLY!")
print("6 worksheets formatted")
print("5 charts created")
print("Conditional formatting added")
print("Excel tables and filters added")
print("================================")
