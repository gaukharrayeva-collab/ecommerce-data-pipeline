
import pandas as pd

# Load processed data
df = pd.read_csv("data/processed/clean_sales.csv")

print("STARTING DATA QUALITY TESTS\n")

# Test 1: Check if data exists
assert not df.empty, "Dataset is empty!"
print("TEST 1 PASSED: Dataset is not empty")

# Test 2: Check missing values
assert df.isnull().sum().sum() == 0, "Missing values found!"
print("TEST 2 PASSED: No missing values")

# Test 3: Check duplicate orders
assert df["order_id"].is_unique, "Duplicate orders found!"
print("TEST 3 PASSED: No duplicate orders")

# Test 4: Check quantity
assert (df["quantity"] > 0).all(), "Invalid quantity!"
print("TEST 4 PASSED: Valid quantities")

# Test 5: Check prices
assert (df["unit_price"] > 0).all(), "Invalid price!"
print("TEST 5 PASSED: Valid prices")

# Test 6: Check total price
expected_total = df["quantity"] * df["unit_price"]

assert (df["total_price"] == expected_total).all(), "Incorrect total price!"
print("TEST 6 PASSED: Correct total prices")

print("\nALL DATA QUALITY TESTS PASSED!")
