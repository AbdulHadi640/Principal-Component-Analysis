# NaN( not a Number)
# None(for object data types)
import pandas as pd
data={
  "Name":["Abubakar",None,"Usman","Ali","Hamza","Anas","Abuzar","Abbas","Hussain"],
  "Age":[10,None,30,40,50,60,39,24,34],
  "Salary":[50000,None,80000,900000,20020,22131,321344,452322,827821],
  "Performance Score":[80,None,56,89,67,90,96,34,56]

 }
df=pd.DataFrame(data)
print(df)
print(df.isnull().sum())
# df.fillna(0,inplace=True)
df["Age"].fillna(df["Age"].mean(),inplace=True)
print(df)
df.dropna(inplace=True)
print(df)
