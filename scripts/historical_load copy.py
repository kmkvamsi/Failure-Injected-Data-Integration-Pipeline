import sys
import pandas as pd

from db_connection import engine
from logger import logger

from validation import (
    validate_customers,
    validate_products,
    validate_orders,
    validate_payments
)

from report_generator import generate_error_report
from lineage import write_lineage

try:

    logger.info("=" * 60)
    logger.info("Historical ETL Pipeline Started")
    logger.info("=" * 60)

    print("\n========== Historical ETL Pipeline ==========\n")

    # -----------------------------------------
    # Select Mode
    # -----------------------------------------

    mode = "normal"

    if len(sys.argv) > 1:
        mode = sys.argv[1].strip().lower()

    if mode not in ["normal", "failure"]:
        print("Usage:")
        print("python scripts/historical_load.py normal")
        print("python scripts/historical_load.py failure")
        exit()

    # -----------------------------------------
    # Read CSV Files
    # -----------------------------------------

    if mode == "normal":

        customers_file = "data/customers.csv"
        products_file = "data/products.csv"
        orders_file = "data/orders.csv"
        payments_file = "data/payments.csv"

        print("Running Normal ETL Pipeline...\n")

    else:

        customers_file = "data/customers_failure.csv"
        products_file = "data/products_failure.csv"
        orders_file = "data/orders_failure.csv"
        payments_file = "data/payments_failure.csv"

        print("Running Failure Injection Pipeline...\n")

    customers = pd.read_csv(customers_file)
    products = pd.read_csv(products_file)
    orders = pd.read_csv(orders_file)
    payments = pd.read_csv(payments_file)

    logger.info("CSV Files Loaded Successfully")

    # -----------------------------------------
    # Validation
    # -----------------------------------------

    logger.info("Running Data Validation")

    errors = []

    errors.extend(validate_customers(customers))
    errors.extend(validate_products(products))
    errors.extend(validate_orders(orders))
    errors.extend(validate_payments(payments))

    # -----------------------------------------
    # Validation Failed
    # -----------------------------------------

    if errors:

        print("\n========== Validation Failed ==========\n")

        logger.error("Validation Failed")

        for error in errors:
            print(error)
            logger.error(error)

        report_file = generate_error_report(errors)

        print(f"\nError Report Saved : {report_file}")

        logger.info(f"Error Report Created : {report_file}")

        sys.exit()

    # -----------------------------------------
    # Load Customers
    # -----------------------------------------

    customers.to_sql(
        "customers",
        con=engine,
        if_exists="append",
        index=False
    )

    write_lineage(
        customers_file.split("/")[-1],
        "customers",
        len(customers),
        "SUCCESS"
    )

    logger.info("Customers Loaded")

    # -----------------------------------------
    # Load Products
    # -----------------------------------------

    products.to_sql(
        "products",
        con=engine,
        if_exists="append",
        index=False
    )

    write_lineage(
        products_file.split("/")[-1],
        "products",
        len(products),
        "SUCCESS"
    )

    logger.info("Products Loaded")

    # -----------------------------------------
    # Load Orders
    # -----------------------------------------

    orders.to_sql(
        "orders",
        con=engine,
        if_exists="append",
        index=False
    )

    write_lineage(
        orders_file.split("/")[-1],
        "orders",
        len(orders),
        "SUCCESS"
    )

    logger.info("Orders Loaded")

    # -----------------------------------------
    # Load Payments
    # -----------------------------------------

    payments.to_sql(
        "payments",
        con=engine,
        if_exists="append",
        index=False
    )

    write_lineage(
        payments_file.split("/")[-1],
        "payments",
        len(payments),
        "SUCCESS"
    )

    logger.info("Payments Loaded")

    # -----------------------------------------
    # Success
    # -----------------------------------------

    logger.info("Historical ETL Pipeline Completed Successfully")

    print("\n=======================================")
    print("Historical ETL Completed Successfully")
    print("=======================================\n")

except Exception as e:

    logger.error(str(e))

    print("\nUnexpected Error")
    print(e)