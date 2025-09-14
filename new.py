
# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Task 1: Load and Explore the Dataset
df = pd.read_csv('sales_data.csv')  # Replace with your actual file path
df['Date'] = pd.to_datetime(df['Date'])  # Ensure Date column is datetime

print("First 5 rows of the dataset:")
print(df.head())

print("\nData types and missing values:")
print(df.info())
print("\nMissing values per column:")
print(df.isnull().sum())

# Clean the dataset (drop rows with missing values)
df_clean = df.dropna()

# Task 2: Basic Data Analysis
print("\nBasic statistics:")
print(df_clean.describe())

# Group by Product and compute mean Revenue
grouped = df_clean.groupby('Product')['Revenue ($)'].mean().reset_index()
print("\nAverage Revenue per Product:")
print(grouped)

# Task 3: Data Visualization
plt.figure(figsize=(12, 6))

# Line Chart: Total Revenue over Time
df_daily = df_clean.groupby('Date')['Revenue ($)'].sum().reset_index()
plt.plot(df_daily['Date'], df_daily['Revenue ($)'], marker='o')
plt.title('Total Revenue Over Time')
plt.xlabel('Date')
plt.ylabel('Revenue ($)')
plt.grid(True)
plt.tight_layout()
plt.show()

# Bar Chart: Average Revenue per Product
plt.figure(figsize=(8, 6))
sns.barplot(x='Product', y='Revenue ($)', data=grouped)
plt.title('Average Revenue by Product')
plt.xlabel('Product')
plt.ylabel('Average Revenue ($)')
plt.tight_layout()
plt.show()

# Histogram: Distribution of Revenue
plt.figure(figsize=(8, 6))
sns.histplot(df_clean['Revenue ($)'], bins=20, kde=True)
plt.title('Revenue Distribution')
plt.xlabel('Revenue ($)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# Scatter Plot: Quantity Sold vs Revenue
plt.figure(figsize=(8, 6))
sns.scatterplot(x='Quantity Sold', y='Revenue ($)', hue='Product', data=df_clean)
plt.title('Quantity Sold vs Revenue')
plt.xlabel('Quantity Sold')
plt.ylabel('Revenue ($)')
plt.legend(title='Product')
plt.tight_layout()
plt.show()

# %%
