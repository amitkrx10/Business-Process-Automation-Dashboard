import sqlite3
import pandas as pd

conn = sqlite3.connect("expenses.db")
df = pd.read_sql("SELECT * FROM expenses", conn)

summary = df.groupby("department")["amount"].sum()

with open("business_report.txt", "w") as f:
    f.write("BUSINESS EXPENSE REPORT\n")
    f.write("=======================\n\n")
    for dept, total in summary.items():
        f.write(f"{dept}: {total:.2f}\n")

conn.close()

print("Business report generated: business_report.txt")
