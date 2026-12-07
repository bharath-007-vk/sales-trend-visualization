# Sales Trend Visualization
# Intern: Bharath P | Intern ID: CIS821 | CODTECH IT SOLUTIONS PRIVATE LIMITED
# NOTE: sales.csv contains SAMPLE data created for learning.

import pandas as pd
import matplotlib.pyplot as plt

# ---------- 1. Load the data ----------
df = pd.read_csv("sales.csv")
df["date"] = pd.to_datetime(df["date"])

# ---------- 2. Calculate sales amount ----------
df["sales_amount"] = df["quantity"] * df["unit_price"]

# ---------- 3. Add a month column ----------
df["month"] = df["date"].dt.strftime("%Y-%m")

# ---------- 4. Group the data ----------
total_sales = df["sales_amount"].sum()
monthly_sales = df.groupby("month")["sales_amount"].sum()
product_sales = df.groupby("product")["sales_amount"].sum().sort_values(ascending=False)

# ---------- 5. Print the results ----------
print("Total sales: Rs.", total_sales)
print()
print("Monthly sales:")
print(monthly_sales)
print()
print("Product-wise sales:")
print(product_sales)
print()
print("Best month:", monthly_sales.idxmax(), "-> Rs.", monthly_sales.max())
print("Best product:", product_sales.idxmax(), "-> Rs.", product_sales.max())

# ---------- 6. Line chart: monthly sales ----------
plt.figure(figsize=(8, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o", color="blue")
plt.title("Monthly Sales Trend (Sample Data)")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.show()

# ---------- 7. Bar chart: product-wise sales ----------
plt.figure(figsize=(8, 5))
plt.bar(product_sales.index, product_sales.values, color="green")
plt.title("Sales by Product (Sample Data)")
plt.xlabel("Product")
plt.ylabel("Sales (Rs.)")
plt.tight_layout()
plt.savefig("sales_by_product.png")
print("product chart saved successfully!")
plt.show()