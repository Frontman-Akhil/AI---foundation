'''import pandas as pd
df = pd.read_csv('messy_sales.csv')

df=df.isnull().sum()
df=df.drop_duplicates().sum()'''

import pandas as pd
df = pd.read_csv('messy_sales.csv')

df["revenue"] = df["Price"] * df["Quantity"]

df["Date"] = pd.to_datetime(df["Date"])
df["Months"] = df["Date"].dt.month_name()
df["category"] = df["Category"].str.title()

print(df)