import pandas as pd
import matplotlib.pyplot as plt
import os

# Load data
base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(base_path, "cleaned_powerlifting.csv"))
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Dots"] = pd.to_numeric(df["Dots"], errors="coerce")
df["TotalKg"] = pd.to_numeric(df["TotalKg"], errors="coerce")

# Sort and calculate progression per lifter
df = df.sort_values(["Name", "Date"])
df["First_Meet"] = df.groupby("Name")["Date"].transform("min")
df["Last_Meet"] = df.groupby("Name")["Date"].transform("max")
df["YearsExperience"] = (df["Last_Meet"] - df["First_Meet"]).dt.days / 365.25

# Get starting total and peak total per lifter
df["StartingTotal"] = df.groupby("Name")["TotalKg"].transform("first")
df["PeakTotal"] = df.groupby("Name")["TotalKg"].transform("max")

# One row per lifter
lifter_summary = df.drop_duplicates(subset="Name")[["Name", "Sex", "StartingTotal", "PeakTotal", "YearsExperience"]]
lifter_summary["TotalGain"] = lifter_summary["PeakTotal"] - lifter_summary["StartingTotal"]
lifter_summary = lifter_summary.dropna(subset=["StartingTotal", "TotalGain", "YearsExperience"])

# Split by sex
male = lifter_summary[lifter_summary["Sex"] == "M"]
female = lifter_summary[lifter_summary["Sex"] == "F"]

# CHART
fig, ax = plt.subplots(figsize=(12, 7))

# Scatter for males
scatter_m = ax.scatter(
    male["StartingTotal"],
    male["TotalGain"],
    c=male["YearsExperience"],
    cmap="Blues",
    alpha=0.7,
    edgecolors="black",
    linewidth=0.4,
    s=80,
    label="Male",
    marker="o"
)

# Scatter for females
scatter_f = ax.scatter(
    female["StartingTotal"],
    female["TotalGain"],
    c=female["YearsExperience"],
    cmap="Reds",
    alpha=0.7,
    edgecolors="black",
    linewidth=0.4,
    s=80,
    label="Female",
    marker="^"
)

# Color bars to show years of experience
cbar_m = plt.colorbar(scatter_m, ax=ax, pad=0.01)
cbar_m.set_label("Years of Experience (Male)", fontsize=9)

cbar_f = plt.colorbar(scatter_f, ax=ax, pad=0.08)
cbar_f.set_label("Years of Experience (Female)", fontsize=9)

ax.set_title("Starting Total vs Total Gain Over Career\nColored by Years of Experience", fontsize=14, fontweight="bold")
ax.set_xlabel("Starting Total (kg)", fontsize=12)
ax.set_ylabel("Total Gain Over Career (kg)", fontsize=12)
ax.legend(fontsize=11)
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("visualization_2_starting_total_vs_gain.png", bbox_inches="tight", dpi=150)
plt.show()

print("Visualization 2 saved!")