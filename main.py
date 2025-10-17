# main.py
# Python program that analyzes and visualizes sales and profit data.

import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
data = pd.read_csv("sales_data.csv")

print("Weekly Sales and Profit Data:")
print(data)
print("\n--- Summary Statistics ---")

# Calculate totals and averages
total_sales = data["Sales"].sum()
total_profit = data["Profit"].sum()
avg_sales = data["Sales"].mean()
avg_profit = data["Profit"].mean()
best_day = data.loc[data["Profit"].idxmax(), "Day"]

print(f"Total Sales: ${total_sales}")
print(f"Total Profit: ${total_profit}")
print(f"Average Sales per Day: ${avg_sales:.2f}")
print(f"Average Profit per Day: ${avg_profit:.2f}")
print(f"Best Day for Profit: {best_day}")

# Visualization 1: Sales and Profit comparison
plt.figure(figsize=(7,4))
plt.plot(data["Day"], data["Sales"], marker="o", label="Sales")
plt.plot(data["Day"], data["Profit"], marker="s", label="Profit")
plt.title("Weekly Sales and Profit Comparison")
plt.xlabel("Day")
plt.ylabel("Amount ($)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("sales_profit_chart.png")
plt.show()

# Visualization 2: Profit distribution (bar chart)
plt.figure(figsize=(7,4))
plt.bar(data["Day"], data["Profit"], color="lightgreen")
plt.title("Profit by Day")
plt.xlabel("Day")
plt.ylabel("Profit ($)")
plt.tight_layout()
plt.savefig("profit_bar_chart.png")
plt.show()
