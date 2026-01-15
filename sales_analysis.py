import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Explore dataset
print("Dataset Shape:", df.shape)
print("\nColumns:")
print(df.columns)
print("\nData Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Handle missing values (if any)
df.fillna(0, inplace=True)

# Remove duplicate records
df.drop_duplicates(inplace=True)

# --- Sales Metrics ---

# 1. Total Revenue
total_revenue = df['Total_Sales'].sum()

# 2. Best Selling Product (by quantity)
best_selling_product = df.groupby('Product')['Quantity'].sum().idxmax()

# 3. Revenue by Region
region_sales = df.groupby('Region')['Total_Sales'].sum()

# 4. Average Order Value
average_order_value = df['Total_Sales'].mean()

# --- Output Report ---
print("\n📊 SALES ANALYSIS REPORT")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Best Selling Product: {best_selling_product}")
print(f"Average Order Value: ₹{average_order_value:,.2f}")

print("\nRevenue by Region:")
print(region_sales)

# Save cleaned data
df.to_csv("cleaned_sales_data.csv", index=False)
