"""
Script 3 — Scatter Plot
========================
Plots units sold vs. revenue, colour-coded by region, with a linear
trend line fitted via numpy polyfit.

Run:  python 3_scatter_plot.py
Requires: pip install pandas matplotlib numpy
"""

import matplotlib
matplotlib.use("Agg")  # ← Fix: must come before importing pyplot

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ── Load data ─────────────────────────────────────────────────────────────────
df = pd.read_csv("sales_data.csv")

# ── Setup ─────────────────────────────────────────────────────────────────────
REGION_COLORS = {
    "North": "#2a78d6",
    "South": "#1baf7a",
    "East":  "#eda100",
    "West":  "#4a3aa7",
}

fig, ax = plt.subplots(figsize=(9, 6))

# ── Plot one scatter series per region ───────────────────────────────────────
for region, grp in df.groupby("region"):
    ax.scatter(
        grp["units_sold"],
        grp["revenue"],
        label=region,
        color=REGION_COLORS[region],
        alpha=0.75,
        s=55,
        edgecolors="white",
        linewidths=0.5,
        zorder=3,
    )

# ── Overall trend line ────────────────────────────────────────────────────────
m, b = np.polyfit(df["units_sold"], df["revenue"], 1)
x_line = np.linspace(df["units_sold"].min(), df["units_sold"].max(), 200)
ax.plot(x_line, m * x_line + b,
        color="#555", linestyle="--", linewidth=1.4,
        label=f"Trend  (slope ${m:.1f}/unit)", zorder=4)

# ── Correlation annotation ────────────────────────────────────────────────────
corr = df["units_sold"].corr(df["revenue"])
ax.text(0.03, 0.96, f"Pearson r = {corr:.2f}",
        transform=ax.transAxes,
        fontsize=10, va="top",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="white",
                  edgecolor="#ccc", alpha=0.8))

# ── Labels & style ────────────────────────────────────────────────────────────
ax.set_xlabel("Units Sold", fontsize=11)
ax.set_ylabel("Revenue (USD)", fontsize=11)
ax.set_title("Units Sold vs. Revenue  (by Region)", fontsize=14,
             fontweight="bold", pad=14)
ax.legend(title="Region", fontsize=10, title_fontsize=10,
          framealpha=0.9, edgecolor="#ddd")
ax.grid(linestyle="--", alpha=0.35, zorder=1)
ax.spines[["top", "right"]].set_visible(False)

plt.tight_layout()
plt.savefig("scatter_plot.png", dpi=150, bbox_inches="tight")
print("✔  scatter_plot.png saved")
plt.show()
