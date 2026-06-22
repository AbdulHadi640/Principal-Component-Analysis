import pandas as pd
data={
  "Name":["Abubakar","Umar","Usman","Ali","Hamza","Anas","Abuzar","Abbas","Hussain"],
  "Age":[10,None,30,40,50,60,39,24,34],
  "Salary":[50000,None,80000,900000,20020,22131,321344,452322,827821],
  "Performance Score":[80,None,56,89,67,90,96,34,56]

 }
df=pd.DataFrame(data)
#interpolation methods linear,polynomial,time
df.interpolate(method="linear",axis=0,inplace=True)