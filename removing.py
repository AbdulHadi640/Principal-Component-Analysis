import pandas as pd
data={
  "Name":["Abubakar","Umar","Usman","Ali","Hamza","Anas","Abuzar","Abbas","Hussain"],
  "Age":[10,20,30,40,50,60,39,24,34],
  "Salary":[50000,40000,80000,900000,20020,22131,321344,452322,827821],
  "Performance Score":[80,95,56,89,67,90,96,34,56]

 }
df=pd.DataFrame(data)
df.drop(columns=["Performance Score","Age"],inplace=True)
print(df)