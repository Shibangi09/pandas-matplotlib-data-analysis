"""
Script 2 — Bar Chart
=====================
Reads sales_data.csv (created by script 1) and plots average revenue
per product category as a colour-coded horizontal bar chart.

Run:  python 2_bar_chart.py
Requires: pip install pandas matplotlib
""" 

import matplotlib.pyplot as plt
import pandas as pd

# ── Load data ─────────────────────────────────────────────────────────────────
df = pd.read_csv("sales_data.csv")

# ── Compute group averages ────────────────────────────────────────────────────
avg_revenue = (
    df.groupby("category")["revenue"]
    .mean()
    .round(2)
    .sort_values(ascending=True)   # ascending so highest bar is at the top
)

print("Average revenue by category:")
print(avg_revenue)

# ── Plot ──────────────────────────────────────────────────────────────────────
COLORS = {
    "Electronics":   "#2a78d6",
    "Clothing":      "#af1b80",
    "Food":          "#eda100",
    "Books":         "#4a3aa7",
    "Home & Garden": "#e34948",
}

colors = [COLORS[cat] for cat in avg_revenue.index]

fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.barh(avg_revenue.index, avg_revenue.values, color=colors,
               height=0.55, zorder=2)

# Value labels inside/outside each bar
for bar, val in zip(bars, avg_revenue.values):
    ax.text(
        val + 6, bar.get_y() + bar.get_height() / 2,
        f"${val:,.0f}",
        va="center", ha="left", fontsize=11, color="#333",
    )

ax.set_xlabel("Average Revenue (USD)", fontsize=11)
ax.set_title("Average Revenue by Product Category", fontsize=14, fontweight="bold", pad=14)
ax.set_xlim(0, avg_revenue.max() * 1.2)
ax.grid(axis="x", linestyle="--", alpha=0.4, zorder=1)
ax.spines[["top", "right", "left"]].set_visible(False)
ax.tick_params(axis="y", labelsize=11)

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=150)
print("\n✔  bar_chart.png saved")
plt.show()