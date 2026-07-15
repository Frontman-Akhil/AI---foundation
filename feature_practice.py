import pandas as pd
df = pd.read_csv('messy_sales.csv')
df["Revenue"] = df["Quantity"] * df["Price"]

'''df["HighValue"] = df["Revenue"] > 300

df["PriceWithTax"] = (df["Price"] * 1.18).round(2)
print(df[["Product", "Revenue", "HighValue", "PriceWithTax"]])'''

by_cat = df.groupby("Category")["Revenue"].sum()

print(by_cat.sort_values(ascending=False))

df["Date"] = pd.to_datetime(df["Date"])
df["Months"] = df["Date"].dt.month_name()

by_month = df.groupby("Months")["Revenue"].sum()
print(by_month.sort_values(ascending=False))

by_cat.to_csv("revenue_by_category.csv")