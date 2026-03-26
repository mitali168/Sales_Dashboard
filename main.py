import pandas as pd
import matplotlib.pyplot as plt
import os

# ==============================
# STEP 1: LOAD DATA
# ==============================
try:
    df = pd.read_csv("data/sales_data.csv")
    print("✅ Data loaded successfully!")
except FileNotFoundError:
    print("❌ sales_data.csv not found. Please check the file path.")
    exit()

# ==============================
# STEP 2: DATA EXPLORATION
# ==============================
print("\n📊 First 5 rows of the dataset:")
print(df.head())

print("\n📋 Dataset Information:")
print(df.info())

# ==============================
# STEP 3: DATA CLEANING
# ==============================
df.dropna(inplace=True)

# Ensure correct data types
df["Quantity"] = df["Quantity"].astype(int)
df["Price"] = df["Price"].astype(float)

# Create Total_Sales column if not present
if "Total_Sales" not in df.columns:
    df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\n🧹 Data cleaned successfully!")

# ==============================
# STEP 4: ANALYSIS
# ==============================
total_revenue = df["Total_Sales"].sum()
average_sale = df["Total_Sales"].mean()
best_product = df.groupby("Product")["Total_Sales"].sum().idxmax()

print("\n📈 SALES SUMMARY")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Average Sale Value: ₹{average_sale:,.2f}")
print(f"Best-Selling Product: {best_product}")

# ==============================
# STEP 5: CREATE OUTPUT FOLDERS
# ==============================
os.makedirs("visualizations", exist_ok=True)

# ==============================
# STEP 6: BAR CHART – SALES BY PRODUCT
# ==============================
sales_by_product = df.groupby("Product")["Total_Sales"].sum()

plt.figure()
sales_by_product.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/sales_by_product.png")
plt.close()

print("📊 Bar chart saved: sales_by_product.png")

# ==============================
# STEP 7: LINE CHART – SALES TREND
# ==============================
df["Date"] = pd.to_datetime(df["Date"])
sales_by_date = df.groupby("Date")["Total_Sales"].sum()

plt.figure()
plt.plot(sales_by_date.index, sales_by_date.values)
plt.title("Sales Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/sales_trend.png")
plt.close()

print("📈 Line chart saved: sales_trend.png")

# ==============================
# STEP 8: PIE CHART – SALES DISTRIBUTION
# ==============================
plt.figure()
sales_by_product.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales Distribution by Product")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/sales_distribution.png")
plt.close()

print("🥧 Pie chart saved: sales_distribution.png")

# ==============================
# STEP 9: FINAL MESSAGE
# ==============================
print("\n🎉 PROJECT COMPLETED SUCCESSFULLY!")
print("Check the 'visualizations' folder for generated charts.")
