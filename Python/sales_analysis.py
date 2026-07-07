# ==========================================
# Sales Analysis Dashboard
# Phase 3 - Python Analysis
# Author: Hari Haran
# ==========================================

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# Load Dataset
# ==========================================

try:
    df = pd.read_csv("../Dataset/SampleSuperstore.csv")
    print("✅ Dataset Loaded Successfully!")
except FileNotFoundError:
    print("❌ Dataset not found!")
    exit()

# ==========================================
# Basic Dataset Information
# ==========================================

print("\n========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== LAST 5 ROWS ==========")
print(df.tail())

print("\n========== DATASET SHAPE ==========")
print(df.shape)

print("\n========== COLUMN NAMES ==========")
print(df.columns)

print("\n========== DATASET INFORMATION ==========")
df.info()

# ==========================================
# Missing Values
# ==========================================

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# ==========================================
# DUPLICATE RECORDS
# ==========================================

print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

# ==========================================
# REMOVE DUPLICATES
# ==========================================

df.drop_duplicates(inplace=True)

print("\n✅ Duplicate Records Removed Successfully!")

# ==========================================
# DATASET SHAPE AFTER CLEANING
# ==========================================

print("\n========== DATASET SHAPE AFTER CLEANING ==========")
print(df.shape)

# ==========================================
# SUMMARY STATISTICS
# ==========================================

print("\n========== SUMMARY STATISTICS ==========")
print(df.describe())

# ==========================================
# DATA TYPES
# ==========================================

print("\n========== DATA TYPES ==========")
print(df.dtypes)

# ==========================================
# UNIQUE VALUES
# ==========================================

print("\n========== UNIQUE CATEGORIES ==========")
print(df["Category"].unique())

print("\n========== UNIQUE REGIONS ==========")
print(df["Region"].unique())

print("\n========== UNIQUE SEGMENTS ==========")
print(df["Segment"].unique())

print("\n✅ Python File 2 Completed Successfully!")

# ==========================================
# KPI ANALYSIS
# ==========================================

print("\n========== KPI ANALYSIS ==========")

# Total Sales
total_sales = df["Sales"].sum()
print(f"Total Sales      : {total_sales:.2f}")

# Total Profit
total_profit = df["Profit"].sum()
print(f"Total Profit     : {total_profit:.2f}")

# Total Orders
total_orders = df["Order_ID"].count()
print(f"Total Orders     : {total_orders}")

# Average Sales
average_sales = df["Sales"].mean()
print(f"Average Sales    : {average_sales:.2f}")

# Average Profit
average_profit = df["Profit"].mean()
print(f"Average Profit   : {average_profit:.2f}")

# Highest Sale
highest_sale = df["Sales"].max()
print(f"Highest Sale     : {highest_sale:.2f}")

# Lowest Sale
lowest_sale = df["Sales"].min()
print(f"Lowest Sale      : {lowest_sale:.2f}")

# Highest Profit
highest_profit = df["Profit"].max()
print(f"Highest Profit   : {highest_profit:.2f}")

# Lowest Profit
lowest_profit = df["Profit"].min()
print(f"Lowest Profit    : {lowest_profit:.2f}")

# Total Quantity Sold
total_quantity = df["Quantity"].sum()
print(f"Total Quantity   : {total_quantity}")


# ==========================================
# SALES BY CATEGORY
# ==========================================

print("\n========== SALES BY CATEGORY ==========")

sales_by_category = df.groupby("Category")["Sales"].sum()
print(sales_by_category)

# ==========================================
# PROFIT BY CATEGORY
# ==========================================

print("\n========== PROFIT BY CATEGORY ==========")

profit_by_category = df.groupby("Category")["Profit"].sum()
print(profit_by_category)


# ==========================================
# SALES BY REGION
# ==========================================

print("\n========== SALES BY REGION ==========")

sales_by_region = df.groupby("Region")["Sales"].sum()
print(sales_by_region)

# ==========================================
# PROFIT BY REGION
# ==========================================

print("\n========== PROFIT BY REGION ==========")

profit_by_region = df.groupby("Region")["Profit"].sum()
print(profit_by_region)


# ==========================================
# TOP 10 CUSTOMERS
# ==========================================

print("\n========== TOP 10 CUSTOMERS ==========")

top_customers = (
    df.groupby("Customer_Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top_customers)


# ==========================================
# TOP 10 PRODUCTS
# ==========================================

print("\n========== TOP 10 PRODUCTS ==========")

top_products = (
    df.groupby("Product_Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print(top_products)


# ==========================================
# MONTHLY SALES
# ==========================================

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

monthly_sales = (
    df.groupby(df["Order_Date"].dt.month)["Sales"]
      .sum()
)

print("\n========== MONTHLY SALES ==========")
print(monthly_sales)

print("\n✅ Python File 3 Completed Successfully!")


# ==========================================
# DATA VISUALIZATION
# ==========================================

import os

# Create folder for charts
os.makedirs("../Images", exist_ok=True)


plt.figure(figsize=(8,5))

sales_by_category.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("../Images/sales_by_category.png")

plt.show()



plt.figure(figsize=(8,5))

profit_by_category.plot(kind="bar")

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("../Images/profit_by_category.png")

plt.show()


plt.figure(figsize=(8,5))

sales_by_region.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("../Images/sales_by_region.png")

plt.show()



plt.figure(figsize=(9,5))

monthly_sales.plot(marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)

plt.tight_layout()

plt.savefig("../Images/monthly_sales.png")

plt.show()



plt.figure(figsize=(10,5))

top_customers.plot(kind="bar")

plt.title("Top 10 Customers")

plt.xlabel("Customer")

plt.ylabel("Sales")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("../Images/top_customers.png")

plt.show()



plt.figure(figsize=(10,5))

top_products.plot(kind="bar")

plt.title("Top 10 Products")

plt.xlabel("Product")

plt.ylabel("Sales")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("../Images/top_products.png")

plt.show()