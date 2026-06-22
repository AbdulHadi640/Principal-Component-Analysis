""""
vertically(row wise)
horizontally(Column wise)
pd.concate([df1,df2],axis=0,ignore_index=True
)
"""
#vertically
import pandas as pd
df_Region1=pd.DataFrame({
    'CoustmerId':[1,2,3,4],
    "Name":["Abdul Hadi","Umar","Mustafa","Hassan"]
})

df_Region2=pd.DataFrame({
    'CoustmerId':[5,6,7,8],
     "Name":["Abdul Rehman","M Umar","Muhammad","Ali Hassan"]
})

df_concat=pd.concat([df_Region1,df_Region2],axis=0,ignore_index=True)
print(df_concat)