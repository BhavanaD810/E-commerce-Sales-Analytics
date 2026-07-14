import pandas as pd

from db_connection import get_connection
conn = get_connection()
query = "SELECT * FROM sales"

df = pd.read_sql(query, conn)

print(df.head())
print(df.info())
print(df.describe())
