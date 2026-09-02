import pandas as pd
from pathlib import Path


# ============================================================
# GLOBAL SALES OPERATIONS & FINANCIAL DATA PLATFORM
# Business Rule Profiling
# ============================================================


# ------------------------------------------------------------
# 1. Locate the project directory
# ------------------------------------------------------------

script_directory = Path(__file__).resolve().parent
project_directory = script_directory.parent

file_path = project_directory / "data" / "raw" / "superstore.csv"


# ------------------------------------------------------------
# 2. Verify source file
# ------------------------------------------------------------

if not file_path.exists():
    raise FileNotFoundError(
        f"Source file was not found: {file_path}"
    )


# ------------------------------------------------------------
# 3. Load source data
# ------------------------------------------------------------

df = pd.read_csv(file_path)


print("\n" + "=" * 70)
print("BUSINESS RULE PROFILING")
print("=" * 70)


# ------------------------------------------------------------
# 4. Sales validation
# ------------------------------------------------------------

invalid_sales = df[df["Sales"] < 0]

print("\n--- SALES VALIDATION ---")
print(f"Negative sales records: {len(invalid_sales):,}")


# ------------------------------------------------------------
# 5. Quantity validation
# ------------------------------------------------------------

invalid_quantity = df[df["Quantity"] <= 0]

print("\n--- QUANTITY VALIDATION ---")
print(f"Invalid quantity records: {len(invalid_quantity):,}")


# ------------------------------------------------------------
# 6. Discount validation
# ------------------------------------------------------------

invalid_discount = df[
    (df["Discount"] < 0) |
    (df["Discount"] > 1)
]

print("\n--- DISCOUNT VALIDATION ---")
print(f"Invalid discount records: {len(invalid_discount):,}")


# ------------------------------------------------------------
# 7. Shipping cost validation
# ------------------------------------------------------------

invalid_shipping_cost = df[df["Shipping.Cost"] < 0]

print("\n--- SHIPPING COST VALIDATION ---")
print(
    f"Negative shipping-cost records: "
    f"{len(invalid_shipping_cost):,}"
)


# ------------------------------------------------------------
# 8. Convert dates for validation
# ------------------------------------------------------------

df["Order.Date"] = pd.to_datetime(
    df["Order.Date"],
    errors="coerce"
)

df["Ship.Date"] = pd.to_datetime(
    df["Ship.Date"],
    errors="coerce"
)


# ------------------------------------------------------------
# 9. Date conversion validation
# ------------------------------------------------------------

invalid_order_dates = df["Order.Date"].isna().sum()
invalid_ship_dates = df["Ship.Date"].isna().sum()

print("\n--- DATE FORMAT VALIDATION ---")
print(f"Invalid Order.Date values: {invalid_order_dates:,}")
print(f"Invalid Ship.Date values : {invalid_ship_dates:,}")


# ------------------------------------------------------------
# 10. Shipping date validation
# ------------------------------------------------------------

invalid_date_sequence = df[
    df["Ship.Date"] < df["Order.Date"]
]

print("\n--- ORDER / SHIP DATE VALIDATION ---")
print(
    f"Ship-before-order records: "
    f"{len(invalid_date_sequence):,}"
)


# ------------------------------------------------------------
# 11. Customer ID consistency
# ------------------------------------------------------------

customer_name_counts = (
    df.groupby("Customer.ID")["Customer.Name"]
    .nunique()
)

inconsistent_customers = customer_name_counts[
    customer_name_counts > 1
]

print("\n--- CUSTOMER MASTER CONSISTENCY ---")
print(
    f"Customer IDs mapped to multiple names: "
    f"{len(inconsistent_customers):,}"
)


# ------------------------------------------------------------
# 12. Product ID consistency
# ------------------------------------------------------------

product_name_counts = (
    df.groupby("Product.ID")["Product.Name"]
    .nunique()
)

inconsistent_products = product_name_counts[
    product_name_counts > 1
]

print("\n--- PRODUCT MASTER CONSISTENCY ---")
print(
    f"Product IDs mapped to multiple names: "
    f"{len(inconsistent_products):,}"
)


# ------------------------------------------------------------
# 13. Customer ID to segment consistency
# ------------------------------------------------------------

customer_segment_counts = (
    df.groupby("Customer.ID")["Segment"]
    .nunique()
)

inconsistent_customer_segments = (
    customer_segment_counts[
        customer_segment_counts > 1
    ]
)

print("\n--- CUSTOMER SEGMENT CONSISTENCY ---")
print(
    f"Customer IDs mapped to multiple segments: "
    f"{len(inconsistent_customer_segments):,}"
)


# ------------------------------------------------------------
# 14. Profit analysis
# ------------------------------------------------------------

negative_profit = df[df["Profit"] < 0]

print("\n--- PROFIT ANALYSIS ---")
print(f"Loss-making records: {len(negative_profit):,}")
print(
    f"Total negative profit: "
    f"{negative_profit['Profit'].sum():,.2f}"
)


# ------------------------------------------------------------
# 15. Record-count column validation
# ------------------------------------------------------------

record_count_values = df["记录数"].unique()

print("\n--- RECORD COUNT COLUMN ---")
print(f"Unique values: {record_count_values}")


# ------------------------------------------------------------
# 16. Business profiling completed
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("BUSINESS RULE PROFILING COMPLETE")
print("=" * 70)