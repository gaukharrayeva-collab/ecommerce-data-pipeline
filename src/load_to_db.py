
import os
import pandas as pd
from sqlalchemy import create_engine, text, Date
from sqlalchemy.engine import URL
from getpass import getpass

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

df = pd.read_csv("data/processed/clean_sales.csv")

df["order_date"] = pd.to_datetime(
    df["order_date"]
).dt.date

with engine.begin() as connection:
    connection.execute(text("TRUNCATE TABLE sales"))

    df.to_sql(
        "sales",
        connection,
        if_exists="append",
        index=False,
        dtype={"order_date": Date()}
    )

print("Data loaded successfully!")
print(f"Total rows loaded: {len(df)}")

engine.dispose()
