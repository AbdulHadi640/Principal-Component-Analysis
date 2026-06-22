#sorting data in one column
# df.sort_valueds(by="Column Name",assending=True/False,inplace=True)
import pandas as pd


data={
    "Name":['Ali','Umar','Usman'],
    "Age":[40,34,53],
    "Salary":[20000,20220,30303]
}

df=pd.DataFrame(data)

# df.sort_values(by="Age",ascending=True,inplace=True)

# print("Sorting Age in DEasending")
# print(df)


#sorting multiple columns
df.sort_values(by=["Age","Name"],ascending=[False,True],inplace=True)
print(df)