import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Load data
df = pd.read_csv("../cleaned_powerlifting.csv")

# Clean and convert date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Convert numeric columns that should be numeric
numeric_columns = [
    "Age",
    "BodyweightKg",
    "WeightClassKg",
    "Best3SquatKg",
    "Best3BenchKg",
    "Best3DeadliftKg",
    "TotalKg",
    "Dots",
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Drop rows where Date is invalid
df = df.dropna(subset=["Date", "Name"])

# Sort by name and date
df = df.sort_values(["Name", "Date"])

# Calculate first meet date per lifter
df["First_Meet"] = df.groupby("Name")["Date"].transform("min")

# Years from first meet to this specific meet
df["Years_of_Experience"] = (df["Date"] - df["First_Meet"]).dt.days / 365.25

# Starting Dots (where the lifter began)
df["StartingDots"] = df.groupby("Name")["Dots"].transform("first")

# Meet number (1st meet, 2nd meet, 3rd meet, etc.)
df["MeetNumber"] = df.groupby("Name").cumcount() + 1

# Encode Sex male = 0, female = 1
le = LabelEncoder()
df["SexEncoded"] = le.fit_transform(df["Sex"].astype(str))

# Keep only rows with required model inputs
required_columns = [
    "SexEncoded",
    "WeightClassKg",
    "Years_of_Experience",
    "StartingDots",
    "MeetNumber",
    "Dots",
]

df = df.dropna(subset=required_columns)

# X and y
X = df[["SexEncoded", "WeightClassKg", "Years_of_Experience", "StartingDots", "MeetNumber"]]
y = df["Dots"]

#split into train and test sets
# Split into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Print R² score
print("Linear Regression trained!")
print(f"R² Score (train): {model.score(X_train, y_train):.3f}")
print(f"R² Score (tesFt): {model.score(X_test, y_test):.3f}")