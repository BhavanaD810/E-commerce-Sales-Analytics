import pandas as pd

df = pd.read_excel("D:\Ecommerce Sales Analysis\dataset\Sample - Superstore_dataset.xls")
df["Postal Code"] = df["Postal Code"].fillna(0)
df["Postal Code"] = df["Postal Code"].astype(int)
print(df.head())
print(df.columns.tolist())

print(df.isnull().sum())

print(df["Postal Code"].isnull().sum())

df = df.drop_duplicates()
df['Order Date'] = pd.to_datetime(df['Order Date'])
print(df.dtypes)

#analysis
print("Total Sales:",df["Sales"].sum())
print("Average Profit: ",df["Profit"].mean())
print("Highest Sale :",df["Sales"].max())
print("Top Categories : ",df.groupby("Category")["Sales"].sum())
df["Month"]=df["Order Date"].dt.month

print("Monthly Sales: ",df.groupby("Month")["Sales"].sum())

print("Total rows in Excel:", len(df))