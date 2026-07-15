import pandas as pd
df = pd.read_csv('messy_sales.csv')

print(df[[ 'Category','Price' ]])

print(df[df["Price"]>200])

print(df[df["Category"].str.lower()== "grocery"])