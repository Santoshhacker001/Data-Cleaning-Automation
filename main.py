# -*- coding: utf-8 -*-
"""
Created on Sun Jul 26 16:46:17 2026

@author: SANTOSH KUMAR SHARMA
"""

import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("data/sales_data.csv")

print("Original Shape:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing customer names
df["Customer"] = df["Customer"].fillna("Unknown")

# Fill missing city
df["City"] = df["City"].fillna("Unknown")

# Fill missing quantity using median
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())

# Fill missing price using mean
df["Price"] = df["Price"].fillna(df["Price"].mean())

# Remove negative quantity
df = df[df["Quantity"] > 0]

# Create Total Amount column
df["Total"] = df["Quantity"] * df["Price"]

print("\nCleaned Shape:", df.shape)

# Save cleaned data
df.to_csv("output/cleaned_data.csv", index=False)

# Sales Summary
summary = df.groupby("Category")["Total"].sum().reset_index()

print(summary)

# Save summary to Excel
with pd.ExcelWriter("output/report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Cleaned Data", index=False)
    summary.to_excel(writer, sheet_name="Summary", index=False)

# Plot Chart
plt.figure(figsize=(7,5))
plt.bar(summary["Category"], summary["Total"])
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()

plt.savefig("output/sales_chart.png")
plt.show()

print("Automation Completed Successfully!")