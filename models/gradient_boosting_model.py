import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Gradient Boosting Model

# Load data
df = pd.read_csv("../cleaned_powerlifting.csv")

# Parse dates safely
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Ensure numeric columns are numeric
df["WeightClassKg"] = pd.to_numeric(df["WeightClassKg"], errors="coerce")
df["Dots"] = pd.to_numeric(df["Dots"], errors="coerce")

# Sort by name and date
df = df.sort_values(["Name", "Date"])

# Calculate first meet date per lifter
df["First_Meet"] = df.groupby("Name")["Date"].transform("min")

# Years from first meet to THIS specific meet
df["Years_of_Experience"] = (df["Date"] - df["First_Meet"]).dt.days / 365.25

# Starting DOTS (where the lifter began)
df["StartingDots"] = df.groupby("Name")["Dots"].transform("first")

# Meet number
df["MeetNumber"] = df.groupby("Name").cumcount() + 1

# Encode Sex: M = 0, F = 1
le = LabelEncoder()
df["SexEncoded"] = le.fit_transform(df["Sex"].astype(str))

# Drop rows with missing values
required_columns = ["SexEncoded", "WeightClassKg", "Years_of_Experience", "StartingDots", "MeetNumber", "Dots"]
df = df.dropna(subset=required_columns)

# X and y
X = df[["SexEncoded", "WeightClassKg", "Years_of_Experience", "StartingDots", "MeetNumber"]]
y = df["Dots"]

# Split into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Gradient Boosting
gb_model = GradientBoostingRegressor(n_estimators=100, learning_rate=0.1, max_depth=4, random_state=42)
gb_model.fit(X_train, y_train)

print("Gradient Boosting trained!")
print(f"R² Score (train): {gb_model.score(X_train, y_train):.3f}")
print(f"R² Score (test): {gb_model.score(X_test, y_test):.3f}")