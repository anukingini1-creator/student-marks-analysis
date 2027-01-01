import pandas as pd

df = pd.read_csv("StudentsPerformance.csv")

print("Rows before cleaning:", len(df))
print("Missing values before cleaning:")
print(df.isna().sum())

df = df.drop_duplicates()
needed_cols = [
    "gender",
    "race/ethnicity",
    "parental level of education",
    "test preparation course",
    "math score",
    "reading score",
    "writing score",
]

df = df[needed_cols]
print("Processed columns:", df.columns.tolist())
print("\nRows after removing duplicates:", len(df))

score_cols = ["math score", "reading score", "writing score"]

print("\nAverage, maximum, and minimum scores:")
print(df[score_cols].agg(["mean", "max", "min"]).round(2))
