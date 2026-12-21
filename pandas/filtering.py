import pandas as pd

df = pd.read_csv("pandas/data.csv")

#filtering = keeping the rows that match a condition


tall_pokemon = df[df["Height"] >= 2]
water_pokemon = df[(df["Type1"] == "Water") | 
                   (df["Type2"] == "Water")]
print(tall_pokemon)
print(water_pokemon)