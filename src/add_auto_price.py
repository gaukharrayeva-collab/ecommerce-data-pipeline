
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

BASE_DIR = Path(__file__).resolve().parent.parent
excel_path = BASE_DIR / "data" / "raw" / "sales.xlsx"

wb = load_workbook(excel_path)
ws = wb["Продажи"]

# Дополнительные столбцы
headers = {
    "H1": "Цена из справочника",
    "I1": "Себестоимость",
    "J1": "Категория",
    "K1": "Выручка",
    "L1": "Валовая прибыль"
}

for address, name in headers.items():
    ws[address] = name
    ws[address].fill = PatternFill(
        "solid", fgColor="17365D"
    )
    ws[address].font = Font(
        bold=True, color="FFFFFF"
    )
    ws[address].alignment = Alignment(
        horizontal="center"
    )

# Автоматические формулы
for row in range(2, 1001):

    # Цена из справочника
    ws[f"H{row}"] = (
        f'=IFERROR(VLOOKUP(D{row},'
        f"'Справочники'!$A$2:$E$10000,3,FALSE),"
        f'"")'
    )

    # Себестоимость
    ws[f"I{row}"] = (
        f'=IFERROR(VLOOKUP(D{row},'
        f"'Справочники'!$A$2:$E$10000,4,FALSE),"
        f'"")'
    )

    # Категория
    ws[f"J{row}"] = (
        f'=IFERROR(VLOOKUP(D{row},'
        f"'Справочники'!$A$2:$E$10000,5,FALSE),"
        f'"")'
    )

    # Выручка по фактической цене продажи
    ws[f"K{row}"] = (
        f'=IF(OR(E{row}="",F{row}=""),"",'
        f'E{row}*F{row})'
    )

    # Предварительная валовая прибыль
    ws[f"L{row}"] = (
        f'=IF(OR(K{row}="",I{row}=""),"",'
        f'K{row}-E{row}*I{row})'
    )

    for col in ["H", "I", "K", "L"]:
        ws[f"{col}{row}"].number_format = '#,##0.00'

    for col in ["H", "I", "J", "K", "L"]:
        ws[f"{col}{row}"].fill = PatternFill(
            "solid", fgColor="E2F0D9"
        )

# Ширина столбцов
for col in ["H", "I", "J", "K", "L"]:
    ws.column_dimensions[col].width = 25

wb.save(excel_path)

print("Автоматические формулы добавлены!")
print("Цена, себестоимость и категория подключены!")
