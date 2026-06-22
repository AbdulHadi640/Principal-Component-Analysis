import pandas as pd
# pd.merge(df1,df2,on="Column name",how="TYpe of join")

df_Coustmers=pd.DataFrame({
    'Coustmer Id':[1,2,3,4],
    'Name':["Muhammad","Ahmad","Mustafa","Tayyab"]
})


df_orders=pd.DataFrame({
        'Coustmer Id':[1,2,3,5],
        'Order Amount':[250,300,50,3000]


})

df_merged=pd.merge(df_Coustmers,df_orders,on='Coustmer Id',how='right')
print(df_merged)
print("hello")