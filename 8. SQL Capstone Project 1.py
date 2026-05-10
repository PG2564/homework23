import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price REAL
)
""")

products = [
    (1, 'Laptop', 12000),
    (2, 'Phone', 7000),
    (3, 'Mouse', 300)
]

cursor.executemany("INSERT INTO products VALUES (?, ?, ?)", products)

conn.commit()

cursor.execute("""
SELECT * FROM products
WHERE price > 500
ORDER BY price DESC
""")

print(cursor.fetchall())

conn.close()