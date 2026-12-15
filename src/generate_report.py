
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

input_path = (
    BASE_DIR / "data" / "processed" / "clean_sales.csv"
)

report_path = (
    BASE_DIR / "reports" / "sales_report.xlsx"
)

report_path.parent.mkdir(parents=True, exist_ok=True)

print("GENERATING ANALYTICAL REPORT...")

# Загрузка обработанных данных
df = pd.read_csv(input_path)

df["order_date"] = pd.to_datetime(df["order_date"])

# Основные бизнес-показатели
revenue = df["total_price"].sum()
cost = df["total_cost"].sum()
profit = df["gross_profit"].sum()

orders = df["order_id"].nunique()
quantity = df["quantity"].sum()
products = df["product"].nunique()

average_check = revenue / orders if orders else 0
margin = profit / revenue * 100 if revenue else 0

# Главный Dashboard
dashboard = pd.DataFrame({
    "Показатель": [
        "Общая выручка",
        "Общая себестоимость",
        "Валовая прибыль",
        "Маржинальность (%)",
        "Количество заказов",
        "Продано товаров",
        "Средний чек",
        "Количество видов товаров"
    ],
    "Значение": [
        round(revenue, 2),
        round(cost, 2),
        round(profit, 2),
        round(margin, 2),
        orders,
        quantity,
        round(average_check, 2),
        products
    ]
})


# Функция группировки аналитики
def create_summary(column):

    result = df.groupby(column).agg(
        orders=("order_id", "nunique"),
        quantity=("quantity", "sum"),
        revenue=("total_price", "sum"),
        cost=("total_cost", "sum"),
        profit=("gross_profit", "sum")
    ).reset_index()

    result["margin"] = (
        result["profit"]
        / result["revenue"] * 100
    ).round(2)

    result = result.sort_values(
        "revenue",
        ascending=False
    )

    result = result.rename(columns={
        "product": "Товар",
        "city": "Город",
        "category": "Категория",
        "month": "Месяц",
        "orders": "Заказы",
        "quantity": "Количество",
        "revenue": "Выручка",
        "cost": "Себестоимость",
        "profit": "Валовая прибыль",
        "margin": "Маржинальность (%)"
    })

    return result


# Аналитика по товарам
by_product = create_summary("product")

# Аналитика по городам
by_city = create_summary("city")

# Аналитика по категориям
by_category = create_summary("category")

# Аналитика по месяцам
df["month"] = (
    df["order_date"].dt.strftime("%Y-%m")
)

by_month = create_summary("month")
by_month = by_month.sort_values("Месяц")

# Подготовка листа продаж
sales = df.drop(columns=["month"]).rename(columns={
    "order_id": "Номер заказа",
    "order_date": "Дата заказа",
    "customer_id": "Клиент",
    "product": "Товар",
    "quantity": "Количество",
    "unit_price": "Цена продажи",
    "city": "Город",
    "catalog_price": "Цена из справочника",
    "cost_price": "Себестоимость единицы",
    "category": "Категория",
    "total_price": "Выручка",
    "total_cost": "Общая себестоимость",
    "gross_profit": "Валовая прибыль",
    "profit_margin": "Маржинальность (%)"
})

# Создание Excel-отчета
with pd.ExcelWriter(
    report_path,
    engine="openpyxl"
) as writer:

    dashboard.to_excel(
        writer,
        sheet_name="Dashboard",
        index=False
    )

    sales.to_excel(
        writer,
        sheet_name="Продажи",
        index=False
    )

    by_product.to_excel(
        writer,
        sheet_name="По товарам",
        index=False
    )

    by_city.to_excel(
        writer,
        sheet_name="По городам",
        index=False
    )

    by_category.to_excel(
        writer,
        sheet_name="По категориям",
        index=False
    )

    by_month.to_excel(
        writer,
        sheet_name="По месяцам",
        index=False
    )

print("================================")
print("ANALYTICAL REPORT CREATED!")
print(f"Revenue: {revenue:,.2f} KZT")
print(f"Gross profit: {profit:,.2f} KZT")
print(f"Profit margin: {margin:.2f}%")
print(f"Orders: {orders}")
print("Excel sheets created: 6")
print(f"Report: {report_path}")
print("================================")
