import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

print("📊 Generating charts...")

conn = sqlite3.connect('../database/sales.db')

# Sales by Category
query = """
SELECT Category, SUM(Sales) as Total_Sales
FROM sales_data
GROUP BY Category
"""
df = pd.read_sql(query, conn)

conn.close()

# Plot
plt.figure()
df.plot(kind='bar', x='Category', y='Total_Sales', legend=False)
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

# Save image
plt.savefig('../output/category_sales.png')

print("✅ Chart saved in output folder")