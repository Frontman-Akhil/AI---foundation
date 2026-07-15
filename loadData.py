'''import pandas as pd
df = pd.read_csv("messy_sales.csv")
print(df.head())

import pandas as pd
df = pd.read_csv('messy_sales.csv')
print(df.tail(3))
print(df.shape)
print(df["Product"].nunique())
'''

import pandas as pd
df = pd.read_csv('messy_sales.csv')
print(df.isnull().sum())

print(df.duplicated().sum())

df = (df.drop_duplicates())

df = df.dropna(subset=["Price"])

df["Quantity"] = df["Quantity"].fillna(0)

print(df.shape)

print(df)