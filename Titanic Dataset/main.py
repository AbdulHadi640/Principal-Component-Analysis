import pandas as pd
df=pd.read_csv(r".\Titanic Dataset\tested.csv")
print(df.head())

df.info()


print(df.describe())

print(f"Shape of DataFrame{df.shape}")
print(f"Name of Columns:{df.columns}")
ID=df[["Age","PassengerId"]]

print(ID)
print(f"Sum of Null Values:\n {df.isnull().sum()}")
# survived_passengers=df["Survived"].value_counts()
# print(f"Sum of survived Passengers: {survived_passengers}")
survived=df[df["Survived"]==1]
print(f"\nSum of survived passengars: {len(survived)}")

not_survived=df[df["Survived"]==0]
print(f"\nSum of Passengers who died: {len(not_survived)}")

male=df[df["Sex"]=="male"]
print(f"Sum of Male passengars :{len(male)}")

female=df[df["Sex"]=="female"]
print(f"\nSum of female passengars: {len(female)}")

passengers_in_upper_class=df[df["Pclass"]==1]

passengers_in_middle_class=df[df["Pclass"]==2]

passengers_in_lower_class=df[df["Pclass"]==3]

print(f"\nSum of Passenger in Upper Class: {len(passengers_in_upper_class)}")
print(f"Sum of Passenger in Middle Class: {len(passengers_in_middle_class)}")
print(f"Sum of Passenger in Lower Class: {len(passengers_in_lower_class)}")



Embarked_from_Q=df[df["Embarked"]=="Q"]
print(f"\nSum of passangers embarked from Q port: {len(Embarked_from_Q)}")

Embarked_from_S=df[df["Embarked"]=="S"]
print(f"Sum of passangers embarked from S port: {len(Embarked_from_S)}")

Embarked_from_C=df[df["Embarked"]=="C"]
print(f"Sum of passangers embarked from C port: {len(Embarked_from_C)}")

average_age=(df["Age"]).mean()
print(f"\nAverage age of passengers is: {average_age}")

under_18_passengers=df[df["Age"]<18]
print(f"\nName of Passengers umder 18:\n {under_18_passengers['Name']}")

oldest_Passenger=df[df["Age"]==df["Age"].max()]
print(f"\nOldest Passenger: {oldest_Passenger['Name']}")

passengers_over_18_survived=df[(df["Age"]>60)&(df["Survived"]==1)]
print(f"\nNUmber of passengers over 18 survived: {len(passengers_over_18_survived)}")



mean_fare_of_upper=passengers_in_upper_class["Fare"].mean()
mean_fare_of_middle=passengers_in_middle_class["Fare"].mean()
mean_fare_of_lower=passengers_in_lower_class["Fare"].mean()

print(f"\nAverage Fare of Upper class Passengars is: {mean_fare_of_upper}")
print(f"Average Fare of Middle class Passengars is: {mean_fare_of_middle}")
print(f"Average Fare of lower class Passengars is:{mean_fare_of_lower}")


male_survived_avg=male["Survived"].mean()*100
female_survived_avg=female["Survived"].mean()*100

print(f"Survival rate of Male:{male_survived_avg}")
print(f"Survival rate of Female:{female_survived_avg}")


survived_from_Q=len(df[(df["Embarked"]=="Q")&(df["Survived"]==1)])
survived_from_S=len(df[(df["Embarked"]=="S")&(df["Survived"]==1)])
survived_from_C=len(df[(df["Embarked"]=="C")&(df["Survived"]==1)])


Avergae_fare_of_survived=survived["Fare"].mean()

Avergae_fare_of_unsurvived=not_survived["Fare"].mean()

print(f"Avergae fare of survived persons: {Avergae_fare_of_survived}")
print(f"Avergae fare of unsurvived persons: {Avergae_fare_of_unsurvived}")

print(df["Age"])

df["Age"].fillna(df["Age"].mean(),inplace=True)
print(df["Age"])


