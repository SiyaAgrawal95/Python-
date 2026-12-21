import pandas as pd

df = pd.read_csv("pandas/data.csv", index_col = "Name")

#selection by column

print(df["Name"])
print(df["Name"].to_string())
print(df[["Name", "Height", "Weight"]])

#selection by rows

print(df)
print(df.loc["Pikachu"])
print(df.loc["Charizard", ["Height", "Weight"]])
print(df.loc["Charizard" : "Blastoise", ["Height", "Weight"]])
print(df.iloc[0:11])
print(df.iloc[0:11:2, 0:3]) #3 columns

#Exercise

pokemon = input("Enter a pokemon name: ")

try:
    print(df.loc[pokemon])
except KeyError:
    print(f"{pokemon} not found")