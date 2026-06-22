import pandas as pd
data={
  "Name":["Abubakar","Umar","Usman","Ali","Hamza","Anas","Abuzar","Abbas","Hussain"],
  "Age":[10,20,30,40,50,60,39,24,34],
  "Salary":[50000,40000,80000,900000,20020,22131,321344,452322,827821],
  "Performance Score":[80,95,56,89,67,90,96,34,56]

 }
df=pd.DataFrame(data)
#df.loc[row_index,column_name]=new_value
df.loc[0,"Salary"]=55000
print(df)

# increasing salary by 5%
df['Salary']=df['Salary']*1.05
print(df)