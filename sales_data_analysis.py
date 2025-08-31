import pandas as pd
import numpy as np

# ======================================================
# 📝 Data Cleaning Checklist
# ======================================================

# customer_details table
# ------------------------------------------------------
# customer_id   : check missing, remove duplicates, ensure type matches basket_details
# sex           : standardize values (Male, Female, Unknown), fix typos/case
# customer_age  : remove negatives/zeros, cap >100 (replace with median), ensure numeric
# tenure        : ensure numeric, remove negatives, check for unrealistic values (>200 months)

# basket_details table
# ------------------------------------------------------
# customer_id   : allow non-unique, check missing, ensure type matches customer_details, remove exact duplicate rows
# product_id    : allow non-unique, check missing, ensure consistent formatting
# basket_date   : convert to datetime, handle invalid (NaT), check missing, verify realistic range (no future/too old dates)
# basket_count  : ensure numeric, remove/fix negatives/zeros, check for unusually high values (outliers)
# ======================================================

data1 = pd.read_csv('basket_details.csv')
data2 = pd.read_csv('customer_details.csv')
print(data1.isnull().sum())# Check for missing values in data1
print(data2.isnull().sum())# Check for missing values in data2

# Handling customer_age anomalies in data2
print("Negative values in 'customer_age':")
print((data2['customer_age'] < 0).sum())# Check for negative values in 'customer_age' column of data2
print("Customer with age > 100:")
print((data2['customer_age'] > 100).sum())# Check for 'customer_age' values greater than 100

# Changing 'customer_age' values greater than 100 to Median age between 0 and 100
median_age = data2[(data2['customer_age'] > 0) & (data2['customer_age'] <= 100)]['customer_age'].median()
print("median age : " , median_age)
data2.loc[(data2['customer_age'] <= 0) | (data2['customer_age'] > 100), 'customer_age'] = median_age
print("Checking again after replacement")
print((data2['customer_age'] > 100).sum())
print((data2['customer_age'] < 0).sum())


# Handling customer_id anomalies in data2
print("\nNon unique id in customer_id : ")
print(len(data2) - data2['customer_id'].nunique()) #nunique function counts all unique customer_id

# Handling sex of customer anomalies in data2
print("\nUnique values in sex column : ")
print(data2['sex'].unique())
data2['sex'] = data2['sex'].replace({'kvkktalepsilindi': 'Unknown', 'UNKNOWN' : 'Unknown'})
print("After handling unique values are : ", data2['sex'].unique())

# Handling tenure column anomalies in data2
print("\nNumber of negative values in tenure : ", (data2['tenure'] < 0).sum())
print(data2['tenure'].max())
print(" Checking the data type if string exists : ",  data2['tenure'].dtype)

# Handling customer_id anomalies in data1
print("\nChecking the data type if string exists : ",  data1['customer_id'].dtype)

# Handling product_id anomalies in data1
print("\ndata type of product id : " , data1['product_id'].dtype)


# Handling basket_date anomalies in data1
print("\nConverting basket_date to datetime and check if any invalid date exists : ")
data1['basket_date'] = pd.to_datetime(data1['basket_date'], errors='coerce')
print(data1['basket_date'].isna().sum())

# Handling basket_count anomalies in data 1
print("\nChecking Max and Min and data type of  basket counts  : ")
print(data1['basket_count'].max())
print(data1['basket_count'].min())
print(data1['basket_count'].dtype)

# ======================================================
# 📊 Data Analysis Checklist
# ======================================================
# 1. Daily Revenue: Group by 'basket_date', sum 'basket_count'
# 2. Top-Selling Products: Group by 'product_id', sum, sort
# 3. Customer Activity: Group by 'customer_id', sum baskets
# 4. Demographics: Merge with customer_details → analyze by sex & age groups
# 5. Tenure Effect: Group by 'tenure' (or ranges), sum baskets
# 6. Summary Statistics: Mean, Median, Min, Max for age, basket_count, tenure

# 1. Daily Revenue
print("\nDaily revenue for the month is : ")
result = data1.groupby('basket_date')['basket_count'].sum()
print(result)

# 2. Top Selling Products
print("\nTop Selling product for the months are : ")
result1 = data1.groupby('product_id')['basket_count'].sum().sort_values(ascending=False).head()
print(result1)

# 3. Customer Activity
print("\nCustomer activity for the month is : ")
result2 = data1.groupby('customer_id')['basket_count'].sum().sort_values(ascending=False).head()
print(result2)

# 4. Demographic Impact
print('\nDemograpy of the customers : ')
data3 = pd.merge(data1,data2,on = "customer_id", how = "inner")           
result3 = data3.groupby('sex')['basket_count'].sum().sort_values(ascending=False)
print(result3)

bins = [0, 18, 25, 40, 60, 100]
labels = ['<18', '18-25', '26-40', '41-60', '60+']
data3['age_group'] = pd.cut(data3['customer_age'], bins=bins, labels=labels, right=False)# right = False means right boundary is excluded
# .cut() slices your  age into bins
result4 = data3.groupby('age_group')['basket_count'].sum()
print(result4)

# 5. Summary Statistics
print("\nThe summary of statistics is : ")
age_means = data2['customer_age'].mean()
age_median = data2['customer_age'].median()
age_min = data2['customer_age'].min()
age_max = data2['customer_age'].max()
print("\nFor age : ")
print(f"Mean : {age_means}\nMedian: {age_median}\nMin: {age_min}\nMax : {age_max}")

basket_means = data1['basket_count'].mean()
basket_median = data1['basket_count'].median()
basket_min = data1['basket_count'].min()
basket_max = data1['basket_count'].max()
print("\nFor basket_count : ")
print(f"Mean : {basket_means}\nMedian: {basket_median}\nMin: {basket_min}\nMax : {basket_max}")

tenure_means = data2['tenure'].mean()
tenure_median = data2['tenure'].median()
tenure_min = data2['tenure'].min()
tenure_max = data2['tenure'].max()
print("\nFor tenure : ")
print(f"Mean : {tenure_means}\nMedian: {tenure_median}\nMin: {tenure_min}\nMax : {tenure_max}")