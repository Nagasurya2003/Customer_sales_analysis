import pandas as pd
file=pd.read_csv("customer_shopping_behavior.csv")
df=pd.DataFrame(file)
print(df.head())
df.info()
print(df["Review Rating"])
print(df.describe())
print(df.isnull().sum())#finding missing value true for missing value false for non mising value .sum() shows us which column the data is missing
##in order to remove the null values we use the drop
df.dropna(axis=0,inplace=False)
df['Review Rating']=df['Review Rating'].interpolate(method='linear')#defalult0=row 1= column inplace=true change the exact data )
print(df.info())


