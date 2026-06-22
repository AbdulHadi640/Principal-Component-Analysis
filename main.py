import pandas as pd
# df=pd.read_csv("squirrel.csv")
# print(df)


# data={
#     "Name":["Ali","Hamza","Umar"],
#     "Age":["10","20","30"],
#     "City":["Sargodha","Lahore","slamabad"]
# }
# df=pd.DataFrame(data)
# df.to_json("output_dataaa.json",index=False)
# print(type(df))

df=pd.read_csv("squirrel.csv")
# print(df.head())
df.info()
