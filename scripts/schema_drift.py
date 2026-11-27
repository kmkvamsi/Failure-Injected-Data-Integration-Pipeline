import pandas as pd

EXPECTED_COLUMNS = [
    "customer_id",
    "name",
    "city",
    "email"
]

df = pd.read_csv("data/customers_schema_drift.csv")

actual_columns = list(df.columns)

extra = set(actual_columns) - set(EXPECTED_COLUMNS)
missing = set(EXPECTED_COLUMNS) - set(actual_columns)

print("Expected Columns :", EXPECTED_COLUMNS)
print("Actual Columns   :", actual_columns)

if extra:
    print("\nExtra Columns Found:")
    print(extra)

if missing:
    print("\nMissing Columns Found:")
    print(missing)

if not extra and not missing:
    print("\nSchema Matches Successfully.")