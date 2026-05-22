import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

#barchart that shows total gains across weight classes and sex to identify which groups progress the most

# Load data
base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(base_path, "cleaned_powerlifting.csv"))
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["WeightClassKg"] = pd.to_numeric(df["WeightClassKg"], errors="coerce")
df["Dots"] = pd.to_numeric(df["Dots"], errors="coerce")

# Sort and calculate progression per lifter
df = df.sort_values(["Name", "Date"])
df["StartingDots"] = df.groupby("Name")["Dots"].transform("first")
df["PeakDots"] = df.groupby("Name")["Dots"].transform("max")

# Get one row per lifter with their progression
lifter_summary = df.drop_duplicates(subset="Name")[["Name", "Sex", "WeightClassKg", "StartingDots", "PeakDots"]]
lifter_summary["Progression"] = lifter_summary["PeakDots"] - lifter_summary["StartingDots"]

# Drop missing weight class
lifter_summary = lifter_summary.dropna(subset=["WeightClassKg", "Sex"])

# Group by sex and weight class, get average progression
grouped = lifter_summary.groupby(["Sex", "WeightClassKg"])["Progression"].mean().reset_index()

male = grouped[grouped["Sex"] == "M"].sort_values("WeightClassKg")
female = grouped[grouped["Sex"] == "F"].sort_values("WeightClassKg")

# ---- CHART ----
fig, ax = plt.subplots(figsize=(14, 7))

# Set bar width and positions
bar_width = 0.35
male_x = np.arange(len(male))
female_x = np.arange(len(female))

all_classes = sorted(lifter_summary["WeightClassKg"].dropna().unique())
male_vals = [grouped[(grouped["Sex"] == "M") & (grouped["WeightClassKg"] == wc)]["Progression"].values[0]
             if len(grouped[(grouped["Sex"] == "M") & (grouped["WeightClassKg"] == wc)]) > 0 else 0
             for wc in all_classes]
female_vals = [grouped[(grouped["Sex"] == "F") & (grouped["WeightClassKg"] == wc)]["Progression"].values[0]
               if len(grouped[(grouped["Sex"] == "F") & (grouped["WeightClassKg"] == wc)]) > 0 else 0
               for wc in all_classes]

x = np.arange(len(all_classes))

bars_m = ax.bar(x - bar_width / 2, male_vals, bar_width, label="Male", color="royalblue", edgecolor="black", linewidth=0.5)
bars_f = ax.bar(x + bar_width / 2, female_vals, bar_width, label="Female", color="salmon", edgecolor="black", linewidth=0.5)

ax.set_title("Average Dots Progression by Weight Class and Sex", fontsize=14, fontweight="bold")
ax.set_xlabel("Weight Class (kg)", fontsize=12)
ax.set_ylabel("Average Dots Gained (Start to Peak)", fontsize=12)
ax.set_xticks(x)
ax.set_xticklabels([str(int(wc)) for wc in all_classes], rotation=45)
ax.legend(fontsize=11)
ax.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig("visualization_1_progression_by_group.png", bbox_inches="tight", dpi=150)
plt.show()
