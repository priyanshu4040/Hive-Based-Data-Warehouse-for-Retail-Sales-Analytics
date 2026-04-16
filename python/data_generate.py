import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# -----------------------------
# SETTINGS
# -----------------------------
NUM_PRODUCTS = 100
NUM_CUSTOMERS = 1000
NUM_STORES = 50
NUM_DAYS = 365
NUM_SALES = 1_000_000   # 1 million

np.random.seed(42)

# -----------------------------
# 1. PRODUCT DIM
# -----------------------------
categories = ["Electronics", "Clothing", "Grocery", "Furniture"]

product_df = pd.DataFrame({
    "product_id": np.arange(1, NUM_PRODUCTS + 1),
    "name": [f"Product_{i}" for i in range(1, NUM_PRODUCTS + 1)],
    "category": np.random.choice(categories, NUM_PRODUCTS),
    "price": np.random.randint(100, 5000, NUM_PRODUCTS)
})

product_df.to_csv("products.csv", index=False)


# -----------------------------
# 2. CUSTOMER DIM
# -----------------------------
cities = ["Nagpur", "Mumbai", "Delhi", "Pune", "Bangalore"]

customer_df = pd.DataFrame({
    "customer_id": np.arange(1, NUM_CUSTOMERS + 1),
    "name": [f"Customer_{i}" for i in range(1, NUM_CUSTOMERS + 1)],
    "city": np.random.choice(cities, NUM_CUSTOMERS),
    "age": np.random.randint(18, 65, NUM_CUSTOMERS)
})

customer_df.to_csv("customers.csv", index=False)


# -----------------------------
# 3. STORE DIM
# -----------------------------
regions = ["North", "South", "East", "West"]

store_df = pd.DataFrame({
    "store_id": np.arange(1, NUM_STORES + 1),
    "store_name": [f"Store_{i}" for i in range(1, NUM_STORES + 1)],
    "location": np.random.choice(regions, NUM_STORES)
})

store_df.to_csv("stores.csv", index=False)


# -----------------------------
# 4. TIME DIM
# -----------------------------
start_date = datetime(2023, 1, 1)

dates = []
for i in range(NUM_DAYS):
    d = start_date + timedelta(days=i)
    dates.append([i+1, d.day, d.month, d.year])

time_df = pd.DataFrame(dates, columns=["date_id", "day", "month", "year"])
time_df.to_csv("time.csv", index=False)


# -----------------------------
# 5. SALES FACT (1 MILLION ROWS)
# -----------------------------
print("Generating 1 million sales records...")

# Random foreign keys
product_ids = np.random.randint(1, NUM_PRODUCTS + 1, NUM_SALES)
customer_ids = np.random.randint(1, NUM_CUSTOMERS + 1, NUM_SALES)
store_ids = np.random.randint(1, NUM_STORES + 1, NUM_SALES)
date_ids = np.random.randint(1, NUM_DAYS + 1, NUM_SALES)

# Quantity
quantities = np.random.randint(1, 10, NUM_SALES)

# Price lookup (fast)
price_map = product_df.set_index("product_id")["price"]
prices = price_map.loc[product_ids].values

# Total amount
total_amount = quantities * prices

# Create DataFrame
sales_df = pd.DataFrame({
    "sale_id": np.arange(1, NUM_SALES + 1),
    "product_id": product_ids,
    "customer_id": customer_ids,
    "store_id": store_ids,
    "date_id": date_ids,
    "quantity": quantities,
    "total_amount": total_amount
})

# Save to CSV
sales_df.to_csv("sales.csv", index=False)

print("✅ Dataset generated successfully!")