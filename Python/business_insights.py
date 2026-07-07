# ==========================================
# Sales Analysis Dashboard
# File 5 - Business Insights
# ==========================================

import pandas as pd
import os

# Create Output folder
os.makedirs("../Output", exist_ok=True)

# Load Dataset
df = pd.read_csv("../Dataset/SampleSuperstore.csv")

# Convert Date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# ===========================
# KPI Summary
# ===========================

summary = {
    "Total Sales": df["Sales"].sum(),
    "Total Profit": df["Profit"].sum(),
    "Total Orders": df["Order_ID"].count(),
    "Total Customers": df["Customer_ID"].nunique(),
    "Total Products": df["Product_ID"].nunique(),
    "Average Sales": df["Sales"].mean(),
    "Average Profit": df["Profit"].mean()
}

summary_df = pd.DataFrame(summary.items(), columns=["Metric", "Value"])

summary_df.to_csv("../Output/kpi_summary.csv", index=False)

print("✅ KPI Summary Exported")

# ===========================
# Sales by Category
# ===========================

category = (
    df.groupby("Category")[["Sales", "Profit"]]
      .sum()
      .reset_index()
)

category.to_csv("../Output/category_summary.csv", index=False)

print("✅ Category Summary Exported")

# ===========================
# Sales by Region
# ===========================

region = (
    df.groupby("Region")[["Sales", "Profit"]]
      .sum()
      .reset_index()
)

region.to_csv("../Output/region_summary.csv", index=False)

print("✅ Region Summary Exported")

# ===========================
# Monthly Sales
# ===========================

monthly = (
    df.groupby(df["Order_Date"].dt.month_name())["Sales"]
      .sum()
      .reset_index()
)

monthly.to_csv("../Output/monthly_sales.csv", index=False)

print("✅ Monthly Sales Exported")

# ===========================
# Top Customers
# ===========================

customers = (
    df.groupby("Customer_Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

customers.to_csv("../Output/top_customers.csv", index=False)

print("✅ Top Customers Exported")

# ===========================
# Top Products
# ===========================

products = (
    df.groupby("Product_Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
      .reset_index()
)

products.to_csv("../Output/top_products.csv", index=False)

print("✅ Top Products Exported")

print("\n🎉 Business Insights Report Generated Successfully!")