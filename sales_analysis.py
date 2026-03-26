# Sales Data Analysis Project

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Loading Sales Dataset...")

# Load dataset
df = pd.read_csv("sales_data.csv")

print(df.head())

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')

# Extract Month & Year
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

# Analysis 1: Monthly Sales

monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid()
plt.show()

# Analysis 2: Top 10 Products

top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(x=top_products.values, y=top_products.index)
plt.title("Top 10 Selling Products")
plt.xlabel("Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.show()

# Analysis 3: Sales by City

city_sales = df.groupby('City')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(x=city_sales.values, y=city_sales.index)
plt.title("Top Cities by Sales")
plt.xlabel("Sales")
plt.ylabel("City")
plt.tight_layout()
plt.show()

print("🎉 Sales Analysis Completed!")
