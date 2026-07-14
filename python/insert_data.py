import pandas as pd
import mysql.connector

# Read Excel file
df = pd.read_excel(
    r"C:\Users\BHAVANA\Downloads\archive (1)\Sample - Superstore_dataset.xls"
)

# Remove duplicates
df = df.drop_duplicates()

# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"]).dt.date
df["Ship Date"] = pd.to_datetime(df["Ship Date"]).dt.date

from db_connection import get_connection
conn = get_connection()

cursor = conn.cursor()

sql = """
INSERT INTO sales(
Order_ID,
Order_Date,
Ship_Date,
Ship_Mode,
Customer_ID,
Customer_Name,
Segment,
Country_Region,
City,
State,
Postal_Code,
Region,
Product_ID,
Category,
Sub_Category,
Product_Name,
Sales,
Quantity,
Discount,
Profit
)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

for _, row in df.iterrows():
    try:
        values = (
            row["Order ID"],
            row["Order Date"],
            row["Ship Date"],
            row["Ship Mode"],
            row["Customer ID"],
            row["Customer Name"],
            row["Segment"],
            row["Country/Region"],
            row["City"],
            row["State"],
            None if pd.isna(row["Postal Code"]) else int(row["Postal Code"]),
            row["Region"],
            row["Product ID"],
            row["Category"],
            row["Sub-Category"],
            row["Product Name"],
            float(row["Sales"]),
            int(row["Quantity"]),
            float(row["Discount"]),
            float(row["Profit"])
        )

        cursor.execute(sql, values)

    except Exception as e:
        print("Error in row:", row["Order ID"], e)

conn.commit()

print("Rows inserted:", len(df))

cursor.close()
conn.close()