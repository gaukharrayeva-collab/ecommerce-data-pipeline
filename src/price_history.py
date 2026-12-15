
import os
import pandas as pd

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


def preserve_historical_prices(df):

    url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER", "postgres"),
        password=os.environ["DB_PASSWORD"],
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME", "ecommerce_db")
    )

    engine = create_engine(url)

    try:
        with engine.connect() as connection:
            history = pd.read_sql(
                text("""
                    SELECT
                        order_id,
                        product,
                        unit_price AS historical_price,
                        cost_price AS historical_cost
                    FROM sales
                """),
                connection
            )
    finally:
        engine.dispose()

    df = df.merge(
        history,
        on=["order_id", "product"],
        how="left",
        validate="one_to_one"
    )

    # Сохраняем цену старого заказа,
    # если фактическая цена не указана
    df["unit_price"] = df["unit_price"].fillna(
        df["historical_price"]
    )

    # Сохраняем историческую себестоимость
    df["cost_price"] = df["historical_cost"].combine_first(
        df["cost_price"]
    )

    saved = df["historical_cost"].notna().sum()

    print(f"Historical costs preserved: {saved}")

    df = df.drop(
        columns=["historical_price", "historical_cost"]
    )

    return df
