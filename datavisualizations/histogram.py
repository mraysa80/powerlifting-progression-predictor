import pandas as pd
import matplotlib.pyplot as plt
import os

# Load data
base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(base_path, "cleaned_powerlifting.csv"))
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["TotalKg"] = pd.to_numeric(df["TotalKg"], errors="coerce")

# Sort and calculate progression per lifter
df = df.sort_values(["Name", "Date"])
df["StartingTotal"] = df.groupby("Name")["TotalKg"].transform("first")
df["PeakTotal"] = df.groupby("Name")["TotalKg"].transform("max")

# One row per lifter
lifter_summary = df.drop_duplicates(subset="Name")[["Name", "Sex", "StartingTotal", "PeakTotal"]]
lifter_summary["TotalGain"] = lifter_summary["PeakTotal"] - lifter_summary["StartingTotal"]
lifter_summary = lifter_summary.dropna(subset=["TotalGain"])

# Split by sex
male = lifter_summary[lifter_summary["Sex"] == "M"]
female = lifter_summary[lifter_summary["Sex"] == "F"]

# CHART
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Male histogram
ax1.hist(male["TotalGain"], bins=30, color="royalblue", edgecolor="black", linewidth=0.5, alpha=0.85)

# Mean and median lines
ax1.axvline(male["TotalGain"].mean(), color="red", linestyle="--", linewidth=1.8, label=f'Mean: {male["TotalGain"].mean():.1f} kg')
ax1.axvline(male["TotalGain"].median(), color="orange", linestyle="--", linewidth=1.8, label=f'Median: {male["TotalGain"].median():.1f} kg')

# Outlier threshold (top 10%)
outlier_threshold_m = male["TotalGain"].quantile(0.90)
ax1.axvline(outlier_threshold_m, color="green", linestyle="--", linewidth=1.8, label=f'Top 10%: {outlier_threshold_m:.1f} kg')

ax1.set_title("Distribution of Total Gains\nMale Lifters", fontsize=13)
ax1.set_xlabel("Total Gain Over Career (kg)", fontsize=11)
ax1.set_ylabel("Number of Lifters", fontsize=11)
ax1.legend(fontsize=10)
ax1.grid(axis='y', alpha=0.3)

# Female histogram
ax2.hist(female["TotalGain"], bins=30, color="salmon", edgecolor="black", linewidth=0.5, alpha=0.85)

# Mean and median lines
ax2.axvline(female["TotalGain"].mean(), color="red", linestyle="--", linewidth=1.8, label=f'Mean: {female["TotalGain"].mean():.1f} kg')
ax2.axvline(female["TotalGain"].median(), color="orange", linestyle="--", linewidth=1.8, label=f'Median: {female["TotalGain"].median():.1f} kg')

# Outliers (top 10%)
outlier_threshold_f = female["TotalGain"].quantile(0.90)
ax2.axvline(outlier_threshold_f, color="green", linestyle="--", linewidth=1.8, label=f'Top 10%: {outlier_threshold_f:.1f} kg')

ax2.set_title("Distribution of Total Gains\nFemale Lifters", fontsize=13)
ax2.set_xlabel("Total Gain Over Career (kg)", fontsize=11)
ax2.set_ylabel("Number of Lifters", fontsize=11)
ax2.legend(fontsize=10)
ax2.grid(axis='y', alpha=0.3)

plt.suptitle("What Does Typical and Outlier Progression Look Like?", fontsize=15, fontweight="bold", y=1.02)
plt.tight_layout()
plt.savefig("visualization_3_total_gains_distribution.png", bbox_inches="tight", dpi=150)
plt.show()


print("\nVisualization 3 saved!")