import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("./data/superstore.csv")

# Show first 5 rows
print("First 5 Rows:")
print(df.head())

print("\n")

# Show dataset info
print("Dataset Info:")
print(df.info())

print("\n")

# Show missing values
print("Missing Values:")
print(df.isnull().sum())

print("\n")

# Show basic statistics
print("Summary Statistics:")
print(df.describe())

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)

# Convert Ship Date to datetime
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)

# Create Year and Month columns
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

print("\nDate conversion successful!")
print(df[['Order Date', 'Year', 'Month']].head())

# ===============================
# BUSINESS ANALYSIS
# ===============================

# Total Sales
total_sales = df['Sales'].sum()

print("\n====================")
print("Total Sales:")
print(total_sales)

# Total Profit
total_profit = df['Profit'].sum()

print("\nTotal Profit:")
print(total_profit)

# Sales by Category
category_sales = df.groupby('Category')['Sales'].sum()

print("\nSales by Category:")
print(category_sales)

# Profit by Region
region_profit = df.groupby('Region')['Profit'].sum()

print("\nProfit by Region:")
print(region_profit)

# ===============================
# MONTHLY SALES ANALYSIS
# ===============================

monthly_sales = df.groupby(['Year', 'Month'])['Sales'].sum()

print("\nMonthly Sales:")
print(monthly_sales.head())


# Reset index for plotting
monthly_sales = monthly_sales.reset_index()

# Create Month-Year column
monthly_sales['MonthYear'] = (
    monthly_sales['Year'].astype(str) + "-" +
    monthly_sales['Month'].astype(str)
)

# Plot Monthly Sales
plt.figure(figsize=(10,5))

plt.plot(
    monthly_sales['MonthYear'],
    monthly_sales['Sales']
)

plt.xticks(rotation=90)

plt.title("Monthly Sales Trend")
plt.xlabel("Month-Year")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("./visuals/monthly_sales_trend.png")

plt.show()


# ===============================
# CATEGORY SALES BAR CHART
# ===============================

plt.figure(figsize=(8,5))

category_sales.plot(kind='bar')

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("./visuals/category_sales.png")

plt.show()


# ===============================
# TOP PRODUCTS ANALYSIS
# ===============================

top_products = (
    df.groupby('Product Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products:")
print(top_products)

# Plot Top Products
plt.figure(figsize=(10,6))

top_products.plot(kind='bar')

plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("./visuals/top_products.png")

plt.show()


# ===============================
# PROFIT BY REGION CHART
# ===============================

region_profit = (
    df.groupby('Region')['Profit']
    .sum()
)

print("\nProfit by Region:")
print(region_profit)

# Plot Profit by Region
plt.figure(figsize=(8,5))

region_profit.plot(kind='bar')

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")

plt.tight_layout()

plt.savefig("./visuals/profit_by_region.png")

plt.show()


# ===============================
# QUANTITY SOLD BY CATEGORY
# ===============================

quantity_category = (
    df.groupby('Category')['Quantity']
    .sum()
)

print("\nQuantity Sold by Category:")
print(quantity_category)

# Plot Quantity Sold by Category
plt.figure(figsize=(8,5))

quantity_category.plot(kind='bar')

plt.title("Quantity Sold by Category")
plt.xlabel("Category")
plt.ylabel("Quantity Sold")

plt.tight_layout()

plt.savefig("./visuals/quantity_by_category.png")

plt.show()

# ===============================
# CREATE FINAL MYSQL-READY CSV
# ===============================

# Convert dates properly
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)

# Rename required columns
df = df.rename(columns={
    'Row ID': 'Row_ID',
    'Order ID': 'Order_ID',
    'Order Date': 'Order_Date',
    'Ship Date': 'Ship_Date',
    'Ship Mode': 'Ship_Mode',
    'Customer ID': 'Customer_ID',
    'Customer Name': 'Customer_Name',
    'Postal Code': 'Postal_Code',
    'Product ID': 'Product_ID',
    'Sub-Category': 'Sub_Category',
    'Product Name': 'Product_Name'
})

# Keep only required 21 columns
df_mysql = df[[
    'Row_ID',
    'Order_ID',
    'Order_Date',
    'Ship_Date',
    'Ship_Mode',
    'Customer_ID',
    'Customer_Name',
    'Segment',
    'Country',
    'City',
    'State',
    'Postal_Code',
    'Region',
    'Product_ID',
    'Category',
    'Sub_Category',
    'Product_Name',
    'Sales',
    'Quantity',
    'Discount',
    'Profit'
]]

# Save final clean CSV
df_mysql.to_csv("./data/superstore_mysql.csv", index=False)

print("\n✅ Final MySQL CSV created successfully!")