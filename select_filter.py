import pandas as pd
df = pd.read_csv('messy_sales.csv')

print(df["Product"])

print(df[['Product','Price']])