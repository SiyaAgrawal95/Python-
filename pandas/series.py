import pandas as pd

print(pd.__version__)

#series = A pandas 1-dimensional labeled array that can hold any data type
#           think of it like a single column in a spreadsheet (1-d)

#list example

data = [100, 102, 104, 200, 202]

series = pd.Series(data, index = ["a", "b", "c", "d", "e"])
print(series)

series.loc["c"] = 28
print(series.loc["c"]) #loc = location by label
print(series.iloc[0]) #iloc = integer location

print(series[series >= 200])

#dictionary example

calories = {"day 1" : 1750, "day 2" :2100, "day 3" : 1700}

series = pd.Series(calories)

print(series)

series.loc["day 1"] += 500
print(series.loc["day 1"])

print(series)

print(series[series >= 2000])
