import pandas as pd
import numpy as np

data = {
    "Name": ["Ananya", "Riya", "Rahul", "Arjun"],
    "Marks": [85, 90, 75, 60],
    "Age": [21, 20, 22, 21]
}

df = pd.DataFrame(data)
print(df)

# Series in pandas----------------------------------------------------------------------

print(df["Name"])

print(df['Marks'])
print(type(df["Marks"]))

print(df[['Marks']])
print(type(df[["Marks"]]))

print(df['Age'])



# Selecting multiple columns and rows--------------------------------------------------------------------

print(df[["Name" , "Marks"]])

# Selectng rows using iloc
print(df.iloc[0]) 
print(type(df.iloc[0])) 

print(df.iloc[0:2])
print(type(df.iloc[0:2]))

# printing a particular value
print(f"Ananya's marks: {df.iloc[0,1]}")

print(df.loc[1])


# Filtering DataFrames using conditions-------------------------------------------------------------

age = print(df[df["Age"]==21])

print(df[df["Marks"] > 75])
