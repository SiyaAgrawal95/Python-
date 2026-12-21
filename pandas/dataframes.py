import pandas as pd

#dataframe = a tabular data structure with rows AND columns. (2-D)
#            similar to an excel spreadsheet

data = {"name" : ["siya", "jane", "sanya"],
        "age" : [30, 34, 23]
}

df = pd.DataFrame(data)
df = pd.DataFrame(data, index= ["employee 1", "employee 2", "employee 3"])

print(df)
print(df.loc["employee 1"])
print(df.iloc[1])

#add a new column
df["job"] = ["cook", "newbie", "cashier"]

#add a new row
new_row = pd.DataFrame([{"name" : "sandy" , "age" : 28, "job" : "cook"}], index =["employee 4"])
df = pd.concat([df, new_row])
print(df)