import pandas as pd
data={
  "Name":["Abubakar","Umar","Usman","Ali","Hamza","Anas","Abuzar","Abbas","Hussain"],
  "Age":[10,20,30,40,50,60,39,24,34],
  "Salary":[50000,40000,80000,900000,20020,22131,321344,452322,827821],
  "Performance Score":[80,95,56,89,67,90,96,34,56]

 }
df=pd.DataFrame(data)
print(df)
print("Descriptive statictics")
print(df.describe())
print(df.info())
print(f"shape: {df.shape}")
print(f"Coloumns: {df.columns} ")
# print(df[["Salary","Age"]])
# print(df[["Name","Age","Salary"]])
#filtered Rows
# filtered_row=df[df["Salary"]>50000]
# #Filtered Rows using nested conditions
# filtered_row2=df[(df["Salary"]>50000) & (df["Salary"]<90000)]
# print(filtered_row2)
# row3=df[df["Salary"]==50000]
# print(f"Row #{row3}")
# max_salary=df[df["Salary"]==df["Salary"].max()]
# print(max_salary)