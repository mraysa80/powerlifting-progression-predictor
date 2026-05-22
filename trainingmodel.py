import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

def train_model():
    # Load data
    df = pd.read_csv("cleaned_powerlifting.csv")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["WeightClassKg"] = pd.to_numeric(df["WeightClassKg"], errors="coerce")
    df["Dots"] = pd.to_numeric(df["Dots"], errors="coerce")

    df = df.sort_values(["Name", "Date"])
    df["First_Meet"] = df.groupby("Name")["Date"].transform("min")
    df["Years_of_Experience"] = (df["Date"] - df["First_Meet"]).dt.days / 365.25
    df["StartingDots"] = df.groupby("Name")["Dots"].transform("first")
    df["MeetNumber"] = df.groupby("Name").cumcount() + 1

    le = LabelEncoder()
    df["SexEncoded"] = le.fit_transform(df["Sex"].astype(str))

    required_columns = ["SexEncoded", "WeightClassKg", "Years_of_Experience", "StartingDots", "MeetNumber", "Dots"]
    df = df.dropna(subset=required_columns)

    X = df[["SexEncoded", "WeightClassKg", "Years_of_Experience", "StartingDots", "MeetNumber"]]
    y = df["Dots"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    #print(f"R² Score (train): {model.score(X_train, y_train):.3f}")
    #print(f"R² Score (test): {model.score(X_test, y_test):.3f}")

    return model

if __name__ == "__main__":
    train_model()