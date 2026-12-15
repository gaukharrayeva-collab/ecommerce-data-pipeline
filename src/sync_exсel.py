
import os
from pathlib import Path

from openpyxl import load_workbook
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

BASE_DIR = Path(__file__).resolve().parent.parent
EXCEL_FILE = BASE_DIR / "data" / "raw" / "sales.xlsx"
TEMP_FILE = EXCEL_FILE.with_name("sales_sync_temp.xlsx")

# Подключение к PostgreSQL
url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.environ["DB_HOST"],
    port=int(os.environ["DB_PORT"]),
    database=os.environ["DB_NAME"]
)

engine = create_engine(url)

# Получение исторической себестоимости
with engine.connect() as connection:
    result = connection.execute(text("""
        SELECT order_id, product, cost_price
        FROM sales
        WHERE cost_price IS NOT NULL
    """))

    history = {
        (int(row.order_id), row.product): float(row.cost_price)
        for row in result
    }

engine.dispose()

# Проверка исходного файла
if not EXCEL_FILE.exists():
    raise FileNotFoundError(EXCEL_FILE)

original_mtime = EXCEL_FILE.stat().st_mtime_ns

# Открытие Excel
wb = load_workbook(EXCEL_FILE)
ws = wb["Продажи"]

updated = 0

# Синхронизация себестоимости
for row in range(2, ws.max_row + 1):

    order_id = ws.cell(row=row, column=1).value
    product = ws.cell(row=row, column=4).value

    if order_id is None or product is None:
        continue

    try:
        key = (int(order_id), str(product).strip())
    except (ValueError, TypeError):
        continue

    if key in history:
        cell = ws.cell(row=row, column=9)
        if cell.value != history[key]:
            cell.value = history[key]
            updated += 1

# Безопасное сохранение
try:
    if updated:
        wb.save(TEMP_FILE)

        if EXCEL_FILE.stat().st_mtime_ns != original_mtime:
            raise RuntimeError("Excel was modified during synchronization")

        os.replace(TEMP_FILE, EXCEL_FILE)
finally:
    wb.close()
    TEMP_FILE.unlink(missing_ok=True)

print(f"Updated rows: {updated}")
print("EXCEL SYNCHRONIZATION COMPLETED!")
