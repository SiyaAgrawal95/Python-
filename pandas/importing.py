
import pandas as pd

df = pd.read_csv("pandas/data.csv")
#df = pd.read_json("pandas/data.json")

print(df)
print(df.to_string())