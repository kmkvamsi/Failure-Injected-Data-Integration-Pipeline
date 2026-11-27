import pandas as pd
from sqlalchemy import text

from db_connection import engine
from logger import logger

logger.info("Incremental Load Started")

# Read new incremental file
new_data = pd.read_csv("data/customers_incremental.csv")

# Read existing customer IDs from MySQL
with engine.connect() as conn:
    existing = pd.read_sql( text("SELECT customer_id FROM customers"), conn )

# Find only new records
new_records = new_data[
    ~new_data["customer_id"].isin(existing["customer_id"])
]

if new_records.empty:
    print("No New Records Found")
    logger.info("No New Records")
else:
    new_records.to_sql(
        "customers",
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(new_records)} New Records")
    logger.info(f"Loaded {len(new_records)} New Records")