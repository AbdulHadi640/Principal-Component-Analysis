import pandas as pd
data={
    "Name":['Ali','Umar','Usman'],
    "Age":[40,34,53],
    "Salary":[20000,20220,30303]
}

df=pd.DataFrame(data)

print(df["Salary"].mean())
print(df["Salary"].sum())