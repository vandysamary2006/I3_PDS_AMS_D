from pathlib import Path 
import pandas as pd 
DATA = Path(__file__).parent # the folder of your script and of the CSV files

df = pd.read_csv(DATA / "students.csv") 
print("Shape:", df.shape)

print("Columns:", df.columns.tolist()) 
print("Students:", df["name"].tolist())

print(df[["age", "gpa"]].mean().round(2))

print("Majors:", df["major"].unique().tolist()) 
print(df["major"].value_counts())

