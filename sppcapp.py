from trainingmodel import train_model
import pandas as pd

#print("Training model...")

#training model
model = train_model()

# ---- USER INPUT ----
print("\n=== Strength Progression Predictions Calculator ===\n")
sex = input("Enter your sex (M/F): ").strip().upper()
weight_class = float(input("Enter your weight class in kg (e.g. 83, 93, 105): "))
current_dots = float(input("Enter your DOTS score at your last meet: "))
years_experience = float(input("How many years have you been competing?(this will be the number of meets you have competed in): "))

sex_encoded = 0 if sex == "M" else 1

print("\n=== Your Projected DOTS Progression ===\n")
print(" Disclaimer: Projections are based on historical data from competitive USA")
print("   raw powerlifters who have achieved 450+ DOTS over 5+ years of")
print("   meet experience. Your projection reflects a similar trajectory.\n")
print(f"Your current DOTS score: {current_dots}")
print(f"Years competing: {years_experience}")
print("-" * 35)
print(f"{'Year':<10} {'Projected DOTS':<15} {'Change':<10}")
print("-" * 35)

best_dots = current_dots
projection_years = [0]
projection_dots = [current_dots]

for year in range(1, 6):
    future_years = years_experience + year
    future_meet = years_experience * 12 + year * 2

    input_data = pd.DataFrame([[sex_encoded, weight_class, future_years, current_dots, future_meet]],
                               columns=["SexEncoded", "WeightClassKg", "Years_of_Experience", "StartingDots", "MeetNumber"])

    prediction = model.predict(input_data)[0]

    if prediction > best_dots:
        best_dots = prediction

    change = best_dots - current_dots
    projection_years.append(year)
    projection_dots.append(best_dots)

    print(f"Year {year:<5} {best_dots:<15.1f} +{change:.1f}")

print("-" * 35)
print(f"Total projected gain: +{projection_dots[-1] - current_dots:.1f} DOTS over 5 years")