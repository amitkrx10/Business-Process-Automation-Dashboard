import pandas as pd

print("Reading expenses.csv...")
df = pd.read_csv(r"C:\Users\Lenovo\Desktop\Business Process Automation + Dashboard\expenses.csv")

print("Total rows:", len(df))
print("Columns:", df.columns.tolist())

# Check missing values
if df.isnull().sum().any():
    print("Missing values found. Cleaning data...")
    df = df.dropna()

# Amount should be positive
df = df[df["amount"] > 0]

# Save cleaned data
df.to_csv("expenses_cleaned.csv", index=False)

print("Data validation complete.")
print("Cleaned file saved as expenses_cleaned.csv")
