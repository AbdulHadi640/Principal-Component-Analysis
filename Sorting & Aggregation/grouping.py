import pandas as pd 
data={
    "Name":['Ali','Umar','Usman','Abubakar','Huzaifa'],
    "Age":[40,34,53,34,67],
    "Salary":[20000,20000,30000,39000,82000]
}

df=pd.DataFrame(data)
grouped=df.groupby("Age")["Salary"].sum()
print(grouped)

#for multiple columns
grouped_coloumns=grouped=df.groupby(["Age","Name"])["Salary"].sum()
print(grouped_coloumns)