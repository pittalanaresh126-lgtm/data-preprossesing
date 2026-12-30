import pandas as pd

df = pd.read_csv("data.csv")
print(df)
print(df.head())
print(df.shape)
print(df.info())
print(df.isnull())
print(df.isnull().sum())
# Fill missing marks using median
median_value = df["Marks"].median()

df["Marks"] = df["Marks"].fillna(median_value)

print(df)
df["Age"]=df["Age"].fillna(df["Age"].median())
df["Department"]=df["Department"].fillna(df["Department"].mode()[0])
print(df.isnull().sum())
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Marks"] < lower_limit) |
    (df["Marks"] > upper_limit)
]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower limit:", lower_limit)
print("Upper limit:", upper_limit)

print("Detected outliers:")
print(outliers)
df["Marks"] = df["Marks"].clip(
    lower=lower_limit,
    upper=upper_limit
)

print(df)
from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()

df["Result"] = le.fit_transform(df["Result"])

print(df)
df = pd.get_dummies(df, columns=["Department"], dtype=int)

print(df)
from sklearn.model_selection import train_test_split

X = df.drop(["Name", "Result"], axis=1)
y = df["Result"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)
print("Training labels:", y_train.shape)
print("Testing labels:", y_test.shape)
import pandas as pd

def validate_data(df):
    if df.empty:
        raise ValueError("Dataset is empty")

    if "Marks" not in df.columns:
        raise ValueError("Marks column is missing")

    if df["Marks"].isnull().any():
        raise ValueError("Marks contains missing values")

    print("Data validation successful")



validate_data(df)

print(df)
if df["Marks"].isnull().any():
    raise ValueError("Marks contains missing values")

# Handle missing Marks
df["Marks"] = df["Marks"].fillna(df["Marks"].median())

# Validate after cleaning
validate_data(df)