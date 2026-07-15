import pandas as pd
df = pd.read_csv("messy_sales.csv")
print(f"Loaded {len(df)} rows")

df = df.drop_duplicates()
df = df.dropna(subset=["Price"])
df["Quantity"] = df["Quantity"].fillna(0)
df["Category"] = df["Category"].str.title()

print(f"Cleaned to {len(df)} rows")

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month_name()

df["Revenue"] = df["Quantity"] * df["Price"]

print("Added Month and Revenue columns")

revenue_by_category = (df.groupby("Category")["Revenue"].sum().sort_values(ascending=False))

print("\n===== Revenue by Category =====")
print(revenue_by_category)

print(f"\nTotal revenue: Rs {df['Revenue'].sum()}")

df.to_csv("cleaned_sales.csv", index=False)
revenue_by_category.to_csv("revenue_by_category.csv")

print("\nSaved cleaned_sales.csv and revenue_by_category.csv")