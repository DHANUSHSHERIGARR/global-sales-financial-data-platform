import pandas as pd
import numpy as np
from pathlib import Path


# ============================================================
# GLOBAL SALES OPERATIONS & FINANCIAL DATA PLATFORM
# Dataset Discovery & Source Data Profiling
# ============================================================


# ------------------------------------------------------------
# 1. Determine the project root directory
# ------------------------------------------------------------

script_directory = Path(__file__).resolve().parent
project_directory = script_directory.parent


# ------------------------------------------------------------
# 2. Define the raw dataset path
# ------------------------------------------------------------

file_path = project_directory / "data" / "raw" / "superstore.csv"


# ------------------------------------------------------------
# 3. Verify that the source file exists
# ------------------------------------------------------------

if not file_path.exists():
    raise FileNotFoundError(
        f"Source file was not found: {file_path}"
    )


# ------------------------------------------------------------
# 4. Load the CSV into a Pandas DataFrame
# ------------------------------------------------------------

df = pd.read_csv(file_path)


# ------------------------------------------------------------
# 5. Dataset size
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DATASET SIZE")
print("=" * 60)

print(f"Number of rows    : {df.shape[0]:,}")
print(f"Number of columns : {df.shape[1]:,}")


# ------------------------------------------------------------
# 6. First five records
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("FIRST 5 RECORDS")
print("=" * 60)

print(df.head())


# ------------------------------------------------------------
# 7. Column names
# ------------------------------------------------------------


print("\n" + "=" * 60)
print("COLUMN NAMES")
print("=" * 60)

for position, column in enumerate(df.columns, start=1):
    print(f"{position:2}. {column}")

# ------------------------------------------------------------
# 8. Data types
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DATA TYPES")
print("=" * 60)

print(df.dtypes)


# ------------------------------------------------------------
# 9. DataFrame information
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DATAFRAME INFORMATION")
print("=" * 60)

df.info()


# ------------------------------------------------------------
# 10. Missing-value analysis
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

missing_values = df.isnull().sum()

print(missing_values)


# ------------------------------------------------------------
# 11. Columns containing missing values
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("COLUMNS WITH MISSING VALUES")
print("=" * 60)

missing_columns = missing_values[missing_values > 0]

if missing_columns.empty:
    print("No missing values found.")
else:
    print(missing_columns)


# ------------------------------------------------------------
# 12. Duplicate-row analysis
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DUPLICATE ROW ANALYSIS")
print("=" * 60)

duplicate_count = df.duplicated().sum()

print(f"Duplicate rows: {duplicate_count:,}")


# ------------------------------------------------------------
# 13. Numerical statistics
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("NUMERICAL SUMMARY")
print("=" * 60)

print(df.describe())


# ------------------------------------------------------------
# 14. Unique-value counts
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("UNIQUE VALUE COUNTS")
print("=" * 60)

for column in df.columns:
    print(f"{column}: {df[column].nunique():,}")


# ------------------------------------------------------------
# 15. Profiling completed
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DATASET DISCOVERY COMPLETE")
print("=" * 60)