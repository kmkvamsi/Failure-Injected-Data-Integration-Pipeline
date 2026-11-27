import re

def validate_customers(df):

    errors = []

    if df.isnull().sum().sum() > 0:
        errors.append("Customers : NULL values found.")

    if df["customer_id"].duplicated().any():
        errors.append("Customers : Duplicate Customer IDs.")

    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    invalid = df[
        ~df["email"].fillna("").astype(str).str.match(email_pattern)
    ]

    if len(invalid) > 0:
        errors.append("Customers : Invalid Email.")

    return errors


def validate_products(df):

    errors = []

    if (df["price"] < 0).any():
        errors.append("Products : Negative Price.")

    if df["product_name"].isnull().any():
        errors.append("Products : Missing Product Name.")

    return errors


def validate_orders(df):

    errors = []

    if (df["quantity"] < 0).any():
        errors.append("Orders : Negative Quantity.")

    return errors


def validate_payments(df):

    errors = []

    if (df["amount"] < 0).any():
        errors.append("Payments : Negative Amount.")

    return errors