
import pandas as pd

# ==================================
# E-COMMERCE DATA ENGINEERING PROJECT
# ETL PIPELINE
# ==================================

# STEP 1: EXTRACT
print("STEP 1: Extracting data...")

df = pd.read_csv("data/raw/sales.csv")

print("Data loaded successfully!")
print(df)

# STEP 2: TRANSFORM
print("\nSTEP 2: Transforming data...")

# Remove duplicate records
df = df.drop_duplicates()

# Remove missing values
df = df.dropna()

# Convert date column
df["order_date"] = pd.to_datetime(df["order_date"])

# Calculate total price
df["total_price"] = df["quantity"] * df["unit_price"]

print("Data transformation completed!")

# STEP 3: LOAD
print("\nSTEP 3: Loading data...")

df.to_csv(
    "data/processed/clean_sales.csv",
    index=False
)

print("Processed data saved successfully!")

print("\nETL PIPELINE COMPLETED!")
