
import os
import pandas as pd

from pathlib import Path
from sqlalchemy import create_engine, MetaData, Table
from sqlalchemy.engine import URL
from sqlalchemy.dialects.postgresql import insert
from getpass import getpass

BASE_DIR = Path(__file__).resolve().parent.parent

# Подключение к PostgreSQL
password = os.getenv("DB_PASSWORD")

if not password:
    password = getpass("Enter PostgreSQL password: ")

url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER", "postgres"),
    password=password,
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME", "ecommerce_db")
)

engine = create_engine(url)

print("Connecting to PostgreSQL...")

# Загрузка обработанных данных
csv_path = BASE_DIR / "data" / "processed" / "clean_sales.csv"

df = pd.read_csv(csv_path)

df["order_date"] = pd.to_datetime(
    df["order_date"]
).dt.date

columns = [
    "order_id",
    "order_date",
    "customer_id",
    "product",
    "quantity",
    "unit_price",
    "city",
    "total_price",
    "catalog_price",
    "cost_price",
    "category",
    "total_cost",
    "gross_profit",
    "profit_margin"
]

df = df[columns]

if df.empty:
    raise ValueError("Dataset is empty!")

if df.isna().any().any():
    raise ValueError("Missing values found!")

if df["order_id"].duplicated().any():
    raise ValueError("Duplicate orders found!")

# Получение структуры таблицы
metadata = MetaData()

sales = Table(
    "sales",
    metadata,
    autoload_with=engine
)

records = df.to_dict(orient="records")

print(f"Orders to process: {len(records)}")

# Безопасная загрузка данных
with engine.begin() as connection:

    for record in records:

        statement = insert(sales).values(**record)

        update_values = {
            column: statement.excluded[column]
            for column in columns
            if column != "order_id"
        }

        statement = statement.on_conflict_do_update(
            index_elements=["order_id"],
            set_=update_values
        )

        connection.execute(statement)

engine.dispose()

print("================================")
print("POSTGRESQL LOAD COMPLETED!")
print(f"Processed orders: {len(records)}")
print("UPSERT completed successfully!")
print("================================")
