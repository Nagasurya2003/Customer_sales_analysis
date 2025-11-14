import pandas as pd
file=pd.read_csv("customer_shopping_behavior.csv")
df=pd.DataFrame(file)
print(df.fillna(df["Review Rating"].mean(),inplace=True))
print(df.isnull().sum())
print(df['Review Rating'].dtype)
