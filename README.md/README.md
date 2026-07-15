# E-Commerce Sales Analytics using Python & SQL

## Overview

This project is an end-to-end E-Commerce Sales Analytics system developed using Python, Pandas, MySQL, SQL, and Matplotlib.

The project reads sales data from an Excel dataset, cleans and processes the data, stores it in a MySQL database, performs business analysis using SQL queries, visualizes insights with charts, and automatically generates a PDF business report.

---
## Dataset

This project uses the publicly available **Sample Superstore** dataset for demonstration purposes. If the dataset is not included in this repository, place it in the appropriate folder before running the project.

## Features

- Data cleaning using Pandas
- Import cleaned data into MySQL
- SQL-based business analysis
- Sales, profit, customer, and regional analysis
- Data visualization using Matplotlib
- Automated PDF report generation
- End-to-end analytics workflow

---

## Tech Stack

- Python
- Pandas
- NumPy
- MySQL
- SQL
- Matplotlib
- FPDF

---

## Project Workflow

```
Excel Dataset
      ↓
Pandas Data Cleaning
      ↓
MySQL Database
      ↓
SQL Analysis
      ↓
Python Analysis
      ↓
Data Visualization
      ↓
PDF Report Generation
```

---

## Project Structure

```
Ecommerce-Sales-Analytics/

├── python/
│   ├── analysis.py
│   ├── cleaning.py
│   ├── db_connection.py
│   ├── insert_data.py
│   ├── pdf_report.py
│   └── visualization.py
│
├── sql/
│   └── analysis_queries.sql
│
├── output/
│   ├── category_sales.png
│   ├── monthly_sales.png
│   ├── profit_distribution.png
│   ├── region_sales.png
│   ├── segment_profit.png
│   ├── top_products.png
│   └── sales_report.pdf
│
├── requirements.txt
└── README.md
```

---

## Business Insights Generated

The project analyzes:

- Total Sales
- Total Profit
- Average Profit
- Category-wise Sales
- Region-wise Sales
- Monthly Sales Trend
- Segment-wise Profit
- Top Selling Products
- Top Customers
- Average Discount
- Highest Revenue Category
- Highest Profit Region

---

## Sample Visualizations

- Category-wise Sales
- Monthly Sales Trend
- Region-wise Sales
- Profit Distribution
- Segment-wise Profit
- Top 10 Products

---

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Create the MySQL database

Run the SQL scripts inside the `sql` folder.

### 3. Update database credentials

Edit `db_connection.py` with your MySQL username and password.

### 4. Run the project

```bash
python cleaning.py
python insert_data.py
python analysis.py
python visualization.py
python pdf_report.py
```

---

## Output

The project generates:

- Sales analytics
- Business insights
- Charts
- Automated PDF report

---

## Author

**Bhavana Dodamani**

## Screenshots

### Category-wise Sales

![Category Sales](output/category_sales.png)

### Monthly Sales Trend

![Monthly Sales](output/monthly_sales.png)

### Region-wise Sales

![Region Sales](output/region_sales.png)

### Profit Distribution

![Profit Distribution](output/profit_distribution.png)