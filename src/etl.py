
import pandas as pd
from pathlib import Path
from price_history import preserve_historical_prices

BASE_DIR = Path(__file__).resolve().parent.parent

excel_path = BASE_DIR / "data" / "raw" / "sales.xlsx"
output_path = BASE_DIR / "data" / "processed" / "clean_sales.csv"

print("STEP 1: EXTRACT")

# Загрузка основных данных о продажах
df = pd.read_excel(
    excel_path,
    sheet_name="Продажи",
    usecols="A:G",
    engine="openpyxl"
)

# Загрузка справочника
catalog = pd.read_excel(
    excel_path,
    sheet_name="Справочники",
    usecols="A:E",
    engine="openpyxl"
)

catalog.columns = [
    "product",
    "city",
    "catalog_price",
    "cost_price",
    "category"
]

# Удаление полностью пустых строк
df = df.dropna(how="all")

# Отдельный справочник городов
cities = catalog["city"].dropna().astype(str).str.strip()

# Справочник товаров
catalog = catalog[
    ["product", "catalog_price", "cost_price", "category"]
].dropna(subset=["product"])

print(f"Загружено заказов: {len(df)}")
print(f"Товаров в справочнике: {len(catalog)}")

print("\nSTEP 2: TRANSFORM")

# Проверка обязательных полей
required = [
    "order_id",
    "order_date",
    "customer_id",
    "product",
    "quantity",
    "city"
]

if df[required].isna().any().any():
    raise ValueError("Обнаружены незаполненные поля заказа!")

# Очистка текстовых значений
df["product"] = df["product"].astype(str).str.strip()
df["city"] = df["city"].astype(str).str.strip()

catalog["product"] = (
    catalog["product"].astype(str).str.strip()
)

# Проверка дубликатов
if df["order_id"].duplicated().any():
    raise ValueError("Обнаружены повторяющиеся номера заказов!")

if catalog["product"].duplicated().any():
    raise ValueError("В справочнике есть повторяющиеся товары!")

# Проверка городов
if not df["city"].isin(cities).all():
    raise ValueError("Обнаружен город вне справочника!")

# Преобразование типов данных
df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="raise"
)

for column in ["order_id", "customer_id", "quantity"]:
    df[column] = pd.to_numeric(
        df[column],
        errors="raise"
    )

    if ((df[column] <= 0) | (df[column] % 1 != 0)).any():
        raise ValueError(f"Некорректные значения: {column}")

    df[column] = df[column].astype(int)

df["unit_price"] = pd.to_numeric(
    df["unit_price"],
    errors="raise"
)

# Объединение продаж со справочником
df = df.merge(
    catalog,
    on="product",
    how="left",
    validate="many_to_one"
)

# Проверка характеристик товаров
if df[["catalog_price", "cost_price", "category"]].isna().any().any():
    raise ValueError("Заполните характеристики товаров в справочнике!")

for column in ["catalog_price", "cost_price"]:
    df[column] = pd.to_numeric(
        df[column],
        errors="raise"
    )
df = preserve_historical_prices(df)
# Если цена продажи не указана,
# используем цену из справочника
df["unit_price"] = df["unit_price"].fillna(
    df["catalog_price"]
)

# Проверка числовых значений
if (df["quantity"] <= 0).any():
    raise ValueError("Количество должно быть больше нуля!")

if (df["unit_price"] <= 0).any():
    raise ValueError("Цена должна быть больше нуля!")

if (df["catalog_price"] <= 0).any():
    raise ValueError("Некорректная цена в справочнике!")

if (df["cost_price"] < 0).any():
    raise ValueError("Себестоимость не может быть отрицательной!")

# Расчет выручки
df["total_price"] = (
    df["quantity"] * df["unit_price"]
).round(2)

# Расчет общей себестоимости
df["total_cost"] = (
    df["quantity"] * df["cost_price"]
).round(2)

# Расчет валовой прибыли
df["gross_profit"] = (
    df["total_price"] - df["total_cost"]
).round(2)

# Расчет маржинальности
df["profit_margin"] = (
    df["gross_profit"] / df["total_price"] * 100
).round(2)

print("\nSTEP 3: LOAD")

# Сохранение обработанных данных
output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== РЕЗУЛЬТАТ ==========")
print(f"Количество заказов: {len(df)}")
print(f"Выручка: {df['total_price'].sum():,.2f} KZT")
print(f"Себестоимость: {df['total_cost'].sum():,.2f} KZT")
print(f"Валовая прибыль: {df['gross_profit'].sum():,.2f} KZT")

if df["total_price"].sum() > 0:
    margin = (
        df["gross_profit"].sum()
        / df["total_price"].sum() * 100
    )
    print(f"Маржинальность: {margin:.2f}%")

print("\nETL PIPELINE COMPLETED!")
