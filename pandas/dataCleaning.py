import pandas as pd

# Data cleaning = the process of fixing/removing:
#                   incomplete, incorrect, or irrelevant data.
#                   ~75% of work done with Pandas is data cleaning.

df = pd.read_csv("pandas/data.csv")

#1. drop irrelevant column

df = df.drop(columns=["Legendary"])

#2. handle missing data
df = df.dropna(subset=["Type2"]) #drop not available
df = df.fillna({"Type2" : "None"}) #replacing data

print(df.to_string())

#3. fix inconsistent values

df["Type1"] = df["Type1"].replace({"Grass" : "GRASS"})

print(df.to_string())

#4. standardize text

df["Name"] = df["Name"].str.lower()

print(df.to_string())

#Fix data types

df["Legendary"] = df["Legendary"].astype(bool)

print(df.to_string())

#6. Remove duplicates

df = df.drop_duplicates()

print(df.to_string())
