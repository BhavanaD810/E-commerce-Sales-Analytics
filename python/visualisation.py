import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector

# Connect to MySQL
from db_connection import get_connection
conn = get_connection()

# Read data from MySQL
query = "SELECT * FROM sales"
df = pd.read_sql(query, conn)

conn.close()

# Convert Order_Date to datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# -------------------------------
# 1. Category-wise Sales
# -------------------------------
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
plt.bar(category_sales.index, category_sales.values)
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("output/category_sales.png")
plt.show()

# -------------------------------
# 2. Profit Distribution
# -------------------------------
plt.figure(figsize=(8,5))
plt.hist(df["Profit"], bins=30)
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("output/profit_distribution.png")
plt.show()

# -------------------------------
# 3. Monthly Sales Trend
# -------------------------------
df["Month"] = df["Order_Date"].dt.month

monthly = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(8,5))
plt.plot(monthly.index, monthly.values, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("output/monthly_sales.png")
plt.show()

# -------------------------------
# 4. Region-wise Sales
# -------------------------------
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8,5))
plt.bar(region_sales.index, region_sales.values)
plt.title("Region-wise Sales")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("output/region_sales.png")
plt.show()

# -------------------------------
# 5. Segment-wise Profit
# -------------------------------
segment_profit = df.groupby("Segment")["Profit"].sum()

plt.figure(figsize=(8,5))
plt.bar(segment_profit.index, segment_profit.values)
plt.title("Segment-wise Profit")
plt.xlabel("Segment")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("output/segment_profit.png")
plt.show()

# -------------------------------
# 6. Top 10 Products
# -------------------------------
top_products = (
    df.groupby("Product_Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(12,6))
plt.barh(top_products.index, top_products.values)
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("output/top_products.png")
plt.show()

print("All charts generated successfully!")