"""
Script 1 — Load CSV & Summary Statistics
=========================================
Generates a synthetic retail sales dataset, saves it as sales_data.csv,
then performs basic pandas analysis (averages, groupby, describe).

Run:  python 1_summary_stats.py
Requires: pip install pandas numpy
"""

import numpy as np
import pandas as pd

# ── 1. Generate & save dataset ────────────────────────────────────────────────
rng = np.random.default_rng(42)

CATEGORIES = ["Electronics", "Clothing", "Food", "Books", "Home & Garden"]
REGIONS    = ["North", "South", "East", "West"]
BASE_REV   = {"Electronics": 420, "Clothing": 85, "Food": 32,
              "Books": 24, "Home & Garden": 110}

n = 200
categories   = rng.choice(CATEGORIES, n)
regions      = rng.choice(REGIONS, n)
units_sold   = rng.integers(1, 19, n)
revenue      = np.array([
    round((BASE_REV[c] + (rng.random() - 0.5) * BASE_REV[c] * 0.6)
          * (0.85 + u * 0.015))
    for c, u in zip(categories, units_sold)
])
discount_pct    = rng.integers(0, 31, n)
satisfaction    = np.clip(
    3.2 + rng.random(n) * 1.5 - discount_pct * 0.02, 1.0, 5.0
).round(1)

df = pd.DataFrame({
    "category":    categories,
    "region":      regions,
    "units_sold":  units_sold,
    "revenue":     revenue,
    "discount_pct": discount_pct,
    "satisfaction": satisfaction,
})

df.to_csv("sales_data.csv", index=False)
print("✔  sales_data.csv written\n")

# ── 2. Load & inspect ─────────────────────────────────────────────────────────
df = pd.read_csv("sales_data.csv")

print("=== Shape ===")
print(df.shape)          # (rows, cols)

print("\n=== First 5 rows ===")
print(df.head())

print("\n=== Data types ===")
print(df.dtypes)

print("\n=== describe() — numeric columns ===")
print(df.describe().round(2))

# ── 3. Column averages ────────────────────────────────────────────────────────
numeric_cols = ["revenue", "units_sold", "discount_pct", "satisfaction"]

print("\n=== Column averages ===")
for col in numeric_cols:
    print(f"  avg {col:15s}: {df[col].mean():.2f}")

# ── 4. GroupBy averages ───────────────────────────────────────────────────────
print("\n=== Average revenue by category ===")
print(df.groupby("category")["revenue"].mean().round(2).sort_values(ascending=False))

print("\n=== Average satisfaction by region ===")
print(df.groupby("region")["satisfaction"].mean().round(2).sort_values(ascending=False))

print("\n=== Average units sold by category ===")
print(df.groupby("category")["units_sold"].mean().round(2).sort_values(ascending=False))

# ── 5. Value counts ───────────────────────────────────────────────────────────
print("\n=== Transactions per category ===")
print(df["category"].value_counts())

print("\n=== Transactions per region ===")
print(df["region"].value_counts())