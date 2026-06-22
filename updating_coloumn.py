import pandas as pd
data={
  "Name":["Abubakar","Umar","Usman","Ali","Hamza","Anas","Abuzar","Abbas","Hussain"],
  "Age":[10,20,30,40,50,60,39,24,34],
  "Salary":[50000,40000,80000,900000,20020,22131,321344,452322,827821],
  "Performance Score":[80,95,56,89,67,90,96,34,56]

 }
df=pd.DataFrame(data)
print(df)
#adding new coloumn using assignment
df["Bonus"]=df["Salary"]*0.1
print(df)
# using insert method at specific index etc..
df.insert(5,"Total Salary",df["Salary"]+df["Bonus"])
print(df)
df.insert(0,"Employee ID",[1001,1002,1003,1004,1005,1006,1007,1008,1009])
print(df)