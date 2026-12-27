
import sqlite3

conn = sqlite3.connect("E-Commerce.db")
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

print("\n1. Creating Index")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_customer
ON orders(customer_id)
""")

print("Index created successfully!")


print("\n2. Query Execution Plan")

query = """
SELECT customers.name, orders.amount
FROM customers
JOIN orders
ON customers.customer_id = orders.customer_id
WHERE orders.customer_id = 1
"""

cursor.execute("EXPLAIN QUERY PLAN " + query)

for row in cursor.fetchall():
    print(row)

print("\n3. Optimized JOIN Query")

cursor.execute("""
SELECT c.name, o.amount
FROM orders o
JOIN customers c
ON o.customer_id = c.customer_id
WHERE o.customer_id = ?
""", (1,))

for row in cursor.fetchall():
    print(row)

print("\n4. Available Indexes")

cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type = 'index'
""")

for row in cursor.fetchall():
    print(row[0])

conn.close()

print("\nQuery Optimization Completed!")
