#1. A boolean filter looks at each row in a DataFrame and returns True or False depending on whether the row meets the condition. You can use this boolean filter to select only the rows that meet the condition.  
#2. df["revenue"] returs a Series object, which is a one-dimensional array-like object that can hold any data type. You can use this Series object to perform operations on the "revenue" column, such as calculating the mean or sum. While df[["revenue"]] returns a DataFrame object, which is a two-dimensional table of data with rows and columns. You can use this DataFrame object to perform operations on the "revenue" column, such as filtering or grouping by other columns.
#3. I would choose pandas because they can quickly change large sets of data, and they have a lot of built-in functions for data analysis.

# --- Exercise 1 ---
import pandas as pd
df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# --- Exercise 2 ---
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# --- Exercise 3 ---
top_5 = df.sort_values('revenue', ascending=False).head(5)
print(top_5)

# --- Exercise 4 ---
big_south =df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

# --- Exercise 5 ---
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# --- Exercise 6 ---
print(df['region'].unique())
print(df['region'].value_counts())

# --- Exercise 7 ---
subset = df[['region', 'product', 'revenue']]
print(subset.shape)

# --- Exercise 8 ---
df.to_csv('data/explored.csv', index=False)