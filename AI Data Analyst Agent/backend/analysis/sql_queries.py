import sqlite3

# Connect to database
connection = sqlite3.connect("data/sales.db")

# Create cursor
cursor = connection.cursor()


# Query 1: Display all records
print("\nALL SALES RECORDS:")

cursor.execute("SELECT * FROM sales")

results = cursor.fetchall()

for row in results:
    print(row)


# Query 2: Calculate total sales
print("\nTOTAL SALES:")

cursor.execute("SELECT SUM(Sales) FROM sales")

result = cursor.fetchone()

print(result[0])


# Query 3: Calculate total profit
print("\nTOTAL PROFIT:")

cursor.execute("SELECT SUM(Profit) FROM sales")

result = cursor.fetchone()

print(result[0])


# Query 4: Sales by product
print("\nSALES BY PRODUCT:")

cursor.execute("""
SELECT Product, SUM(Sales)
FROM sales
GROUP BY Product
""")

results = cursor.fetchall()

for row in results:
    print(row)


# Close connection
connection.close()