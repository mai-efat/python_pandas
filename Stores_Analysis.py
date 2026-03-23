import datetime as dt

import pandas as pd

df=pd.read_csv("G:\\vscode\\Data_analysis\\sales.csv")
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values(['store_id', 'date'])
df['month']=df['date'].dt.month
df['year']=df['date'].dt.year
df['units_sold']=df['units_sold'].fillna(0)
df['revenue']=df['units_sold'] * df['price']
sum_revenue=df.groupby(['store_id','month'])['revenue'].sum().reset_index()
sum_revenue['rolling_average']=sum_revenue.groupby('store_id')['revenue'].transform(lambda x: x.rolling(window=3).mean().bfill())
print(df)

print('-----------------------------')
print(sum_revenue)
print('-----------------------------')

month=sum_revenue[sum_revenue['revenue']<sum_revenue['rolling_average']*0.80]
print('-----------------------------')
print(month)
print('-----------------------------')
top_least_performing = sum_revenue[sum_revenue['revenue']<sum_revenue['rolling_average']]
top_5_underperforming = top_least_performing['store_id'].value_counts().head(5)

print(top_5_underperforming)

