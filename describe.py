import pandas as pd
file=pd.read_csv("customer_shopping_behavior.csv")
df=pd.DataFrame(file)

print(df["Category"])
df["Review Rating"]=df.groupby("Category")["Review Rating"].transform(lambda x: x.fillna(x.median()))

print(df["Review Rating"])