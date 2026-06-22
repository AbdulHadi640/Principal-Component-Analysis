import pandas as pd
df=pd.read_csv("squirrel.csv")
black=df[df["Primary Fur Color"]=="Black"]
black_color=len(black)
gray=df[df["Primary Fur Color"]=="Gray"]
gray_color=len(gray)
red=df[df["Primary Fur Color"]=="Cinnamon"]
red_color=len(red)


color_dic={
        "Color":["Black ","Gray","Cinnamon"],
        "Count":[black_color,gray_color,red_color]

}

squirrel_color_count=pd.DataFrame(color_dic)
squirrel_color_count.to_csv("Squirrel_color_count.csv")