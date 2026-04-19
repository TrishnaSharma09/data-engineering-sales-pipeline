import sqlite3
import pandas as pd

print("🔍 Running SQL queries...")

# Connect to database
conn = sqlite3.connect('../database/sales.db')

# 1. Total sales
query1 = "SELECT SUM(Sales) as Total_Sales FROM sales_data"
result1 = pd.read_sql(query1, conn)
print("\n💰 Total Sales:")
print(result1)

# 2. Sales by Category
query2 = """
SELECT Category, SUM(Sales) as Total_Sales
FROM sales_data
GROUP BY Category
"""
result2 = pd.read_sql(query2, conn)
print("\n🏷️ Sales by Category:")
print(result2)

# 3. Top 5 Cities by Sales
query3 = """
SELECT City, SUM(Sales) as Total_Sales
FROM sales_data
GROUP BY City
ORDER BY Total_Sales DESC
LIMIT 5
"""
result3 = pd.read_sql(query3, conn)
print("\n🏙️ Top 5 Cities by Sales:")
print(result3)

conn.close()
print("\n✅ SQL queries completed!")