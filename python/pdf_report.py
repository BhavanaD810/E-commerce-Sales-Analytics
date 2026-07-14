import pandas as pd
from fpdf import FPDF
from datetime import datetime

# -----------------------
# Connect to MySQL
# -----------------------

from db_connection import get_connection

conn = get_connection()

df = pd.read_sql("SELECT * FROM sales", conn)

conn.close()


# -----------------------
# Data Preparation
# -----------------------

df["Order_Date"] = pd.to_datetime(df["Order_Date"])


# -----------------------
# KPI Calculations
# -----------------------

total_orders = len(df)

total_sales = df["Sales"].sum()

total_profit = df["Profit"].sum()

average_profit = df["Profit"].mean()


# Category-wise Sales

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)


# Top 10 Products

top_products = (
    df.groupby("Product_Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)



# -----------------------
# Business Insights Calculations
# -----------------------

# Highest Revenue Category

highest_category = category_sales.idxmax()


# Best Selling Product

highest_product = top_products.idxmax()


# Highest Profit Region

highest_region = (
    df.groupby("Region")["Profit"]
    .sum()
    .idxmax()
)


# Highest Sales Month

monthly_sales = (
    df.groupby(df["Order_Date"].dt.month_name())["Sales"]
    .sum()
)

highest_month_name = monthly_sales.idxmax()


# Top Customer

top_customer = (
    df.groupby("Customer_Name")["Sales"]
    .sum()
    .idxmax()
)


# Average Discount

average_discount = df["Discount"].mean() * 100



# -----------------------
# Create PDF
# -----------------------

pdf = FPDF()

pdf.set_auto_page_break(
    auto=True,
    margin=15
)



# =========================
# Cover Page
# =========================

pdf.add_page()

pdf.set_font(
    "Arial",
    "B",
    20
)

pdf.cell(
    190,
    15,
    "E-Commerce Sales Analytics Report",
    ln=True,
    align="C"
)


pdf.ln(10)


pdf.set_font(
    "Arial",
    "",
    13
)


pdf.cell(
    190,
    10,
    f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
    ln=True
)


pdf.ln(10)


pdf.multi_cell(
    0,
    8,
    "This report presents an end-to-end E-Commerce Sales "
    "Analytics project developed using Python, Pandas, "
    "MySQL, SQL and Matplotlib.\n\n"
    "The dataset was cleaned using Pandas, stored in "
    "MySQL, analyzed using SQL queries, visualized using "
    "Matplotlib and summarized into this automated PDF report."
)



# =========================
# KPI Summary
# =========================

pdf.add_page()


pdf.set_font(
    "Arial",
    "B",
    16
)

pdf.cell(
    190,
    10,
    "Key Performance Indicators",
    ln=True
)


pdf.ln(5)


pdf.set_font(
    "Arial",
    "",
    12
)


pdf.cell(
    190,
    10,
    f"Total Orders : {total_orders}",
    ln=True
)


pdf.cell(
    190,
    10,
    f"Total Sales : Rs. {total_sales:,.2f}",
    ln=True
)


pdf.cell(
    190,
    10,
    f"Total Profit : Rs. {total_profit:,.2f}",
    ln=True
)


pdf.cell(
    190,
    10,
    f"Average Profit : Rs. {average_profit:,.2f}",
    ln=True
)



# =========================
# Category Sales
# =========================

pdf.add_page()


pdf.set_font(
    "Arial",
    "B",
    16
)

pdf.cell(
    190,
    10,
    "Category-wise Sales",
    ln=True
)


pdf.ln(5)


pdf.set_font(
    "Arial",
    "",
    12
)


for cat, val in category_sales.items():

    pdf.cell(
        120,
        8,
        str(cat)
    )

    pdf.cell(
        60,
        8,
        f"Rs. {val:,.2f}",
        ln=True
    )



# =========================
# Top Products
# =========================

pdf.add_page()


pdf.set_font(
    "Arial",
    "B",
    16
)


pdf.cell(
    190,
    10,
    "Top 10 Products",
    ln=True
)


pdf.ln(5)


pdf.set_font(
    "Arial",
    "",
    10
)


for product, val in top_products.items():

    pdf.multi_cell(
        0,
        7,
        f"{product} : Rs. {val:,.2f}"
    )



# =========================
# Business Insights
# =========================

pdf.add_page()


pdf.set_font(
    "Arial",
    "B",
    16
)


pdf.cell(
    190,
    10,
    "Business Insights",
    ln=True
)


pdf.ln(5)


pdf.set_font(
    "Arial",
    "",
    12
)


insights = f"""
Executive Summary

This report analyzes E-Commerce sales data using
Python, SQL and MySQL to understand sales performance,
customer behavior, regional trends and profitability.


Key Business Insights

1. Total Orders Processed:
   {total_orders}


2. Total Sales:
   Rs. {total_sales:,.2f}


3. Total Profit:
   Rs. {total_profit:,.2f}


4. Average Profit per Order:
   Rs. {average_profit:,.2f}


5. Highest Revenue Category:
   {highest_category}


6. Best Selling Product:
   {highest_product}


7. Highest Profit Region:
   {highest_region}


8. Highest Sales Month:
   {highest_month_name}


9. Top Customer:
   {top_customer}


10. Average Discount Offered:
    {average_discount:.2f}%


Conclusion:

The analysis provides insights into category performance,
customer value, regional contribution and sales trends.

These insights can support better decisions related to
inventory management, pricing strategy and customer
targeting.
"""


pdf.multi_cell(
    0,
    8,
    insights
)



# =========================
# Add Charts
# =========================

charts = [

("Category Sales",
"output/category_sales.png"),

("Profit Distribution",
"output/profit_distribution.png"),

("Monthly Sales Trend",
"output/monthly_sales.png"),

("Region Sales",
"output/region_sales.png"),

("Segment Profit",
"output/segment_profit.png"),

("Top Products",
"output/top_products.png")

]


for title, path in charts:


    pdf.add_page()


    pdf.set_font(
        "Arial",
        "B",
        15
    )


    pdf.cell(
        190,
        10,
        title,
        ln=True,
        align="C"
    )


    pdf.ln(5)


    pdf.image(
        path,
        x=15,
        w=180
    )



# -----------------------
# Save PDF
# -----------------------

pdf.output(
    "output/sales_report.pdf"
)


print(
    "Professional PDF Report Generated Successfully!"
)