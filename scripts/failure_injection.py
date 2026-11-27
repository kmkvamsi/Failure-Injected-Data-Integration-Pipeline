import pandas as pd

# -------------------------
# Customers
# -------------------------
customers = pd.read_csv("data/customers.csv")

# Duplicate Customer ID
customers.loc[3, "customer_id"] = customers.loc[0, "customer_id"]

# Missing Email
customers.loc[1, "email"] = None

# Invalid Email
customers.loc[2, "email"] = "wrongemail"

customers.to_csv("data/customers_failure.csv", index=False)

# -------------------------
# Products
# -------------------------
products = pd.read_csv("data/products.csv")

# Negative Price
products.loc[1, "price"] = -500

# Missing Product Name
products.loc[2, "product_name"] = None

products.to_csv("data/products_failure.csv", index=False)

# -------------------------
# Orders
# -------------------------
orders = pd.read_csv("data/orders.csv")

# Invalid Customer ID
orders.loc[2, "customer_id"] = 999

# Negative Quantity
orders.loc[3, "quantity"] = -5

orders.to_csv("data/orders_failure.csv", index=False)

# -------------------------
# Payments
# -------------------------
payments = pd.read_csv("data/payments.csv")

# Negative Amount
payments.loc[1, "amount"] = -1000

payments.to_csv("data/payments_failure.csv", index=False)

print("Failure Injection Completed Successfully")