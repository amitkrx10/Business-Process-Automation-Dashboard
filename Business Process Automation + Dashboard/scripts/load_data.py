import pandas as pd
import sqlite3

print("Loading cleaned data...")
df = pd.read_csv("expenses_cleaned.csv")

conn = sqlite3.connect("expenses.db")
df.to_sql("expenses", conn, if_exists="replace", index=False)
conn.close()

print("Data successfully loaded into expenses.db")
