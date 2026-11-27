from db_connection import engine

with engine.begin() as conn:
    conn.exec_driver_sql("DELETE FROM payments")
    conn.exec_driver_sql("DELETE FROM orders")
    conn.exec_driver_sql("DELETE FROM products")
    conn.exec_driver_sql("DELETE FROM customers")

print("Tables cleared successfully.")