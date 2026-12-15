
import pandas as pd
import math
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

csv_path = BASE_DIR / "data" / "processed" / "clean_sales.csv"

df = pd.read_csv(csv_path)

print("STARTING DATA QUALITY TESTS\n")


def check(condition, message):
    if not condition:
        raise ValueError(f"TEST FAILED: {message}")

    print(f"PASSED: {message}")


def equal_values(actual, expected):
    return all(
        math.isclose(a, b, rel_tol=0, abs_tol=0.005001)
        for a, b in zip(actual, expected)
    )


# TEST 1: Наличие данных
check(not df.empty, "Dataset is not empty")

# TEST 2: Пропущенные значения
check(
    not df.isna().any().any(),
    "No missing values"
)

# TEST 3: Уникальность заказов
check(
    df["order_id"].is_unique,
    "No duplicate orders"
)

# TEST 4: Количество товаров
check(
    ((df["quantity"] > 0) &
     (df["quantity"] % 1 == 0)).all(),
    "Valid quantities"
)

# TEST 5: Цена продажи
check(
    (df["unit_price"] > 0).all(),
    "Valid prices"
)

# TEST 6: Выручка
expected_revenue = (
    df["quantity"] * df["unit_price"]
).round(2)

check(
    equal_values(df["total_price"], expected_revenue),
    "Correct revenue"
)

# TEST 7: Себестоимость
check(
    (df["cost_price"] >= 0).all(),
    "Valid cost prices"
)

# TEST 8: Общая себестоимость
expected_cost = (
    df["quantity"] * df["cost_price"]
).round(2)

check(
    equal_values(df["total_cost"], expected_cost),
    "Correct total cost"
)

# TEST 9: Валовая прибыль
expected_profit = (
    df["total_price"] - df["total_cost"]
).round(2)

check(
    equal_values(df["gross_profit"], expected_profit),
    "Correct gross profit"
)

# TEST 10: Маржинальность
expected_margin = (
    df["gross_profit"] / df["total_price"] * 100
).round(2)

check(
    equal_values(df["profit_margin"], expected_margin),
    "Correct profit margin"
)

# TEST 11: Категории товаров
check(
    df["category"].astype(str).str.strip().ne("").all(),
    "Valid product categories"
)

# TEST 12: Даты заказов
check(
    pd.to_datetime(
        df["order_date"], errors="coerce"
    ).notna().all(),
    "Valid order dates"
)

print("\n================================")
print("ALL 12 DATA QUALITY TESTS PASSED!")
print(f"Checked orders: {len(df)}")
print("================================")
