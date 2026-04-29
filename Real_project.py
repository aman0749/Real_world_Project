import pandas as pd

df = pd.read_csv("real_world_retail_dataset.csv")

print(df.head())


print(df.info())

print(df.isnull().sum())

df.drop_duplicates(inplace=True)

df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month

region_sales = df.groupby('Region')['Sales'].sum()
print(region_sales)


category_profit = df.groupby('Product_Category')['Profit'].sum()
print(category_profit)

segment_sales = df.groupby('Customer_Segment')['Sales'].sum()
print(segment_sales)

discount_profit = df.groupby('Discount_%')['Profit'].mean()
print(discount_profit)

monthly_sales = df.groupby('Month')['Sales'].sum()
print(monthly_sales)


import matplotlib.pyplot as plt

region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.ylabel("Total Sales")
plt.show()

category_profit.plot(kind='bar')
plt.title("Profit by Category")
plt.show()

monthly_sales.plot(kind='line')
plt.title("Monthly Sales Trend")
plt.show()

import seaborn as sns

sns.scatterplot(x='Discount_%', y='Profit', data=df)
plt.title("Discount vs Profit")
plt.show()