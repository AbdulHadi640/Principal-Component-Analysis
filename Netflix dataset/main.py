import pandas as pd

df=pd.read_csv(r".\Netflix dataset\netflix_titles.csv")
print(df.head())
print(df.describe())
print(df.info())
print(df.shape)
print(df.columns)

print(df.dtypes)
tv_shows=df[df["type"]=="TV Show"]
print(f"TV shows in dataset {len(tv_shows)}")

movie=df[df["type"]=="Movie"]

print(f"Movies in dataset {len(movie)}")
print(df["type"].value_counts())
rating=df["rating"].unique()
print(rating)

null=df["director"].isnull().sum()
print(f"sum of titles missing in director column {null}")

top_countries=df["country"].value_counts().head()
print(top_countries)
# filter tv shows from united state movies from india
tv_shows_us=df[(df["type"]=="TV Show")&(df["country"]=="United States")]
print(f"Tv shows from United States: \n{tv_shows_us}")

movies_from_india=df[(df["type"]=="Movie")&(df["country"]=="India")]
print(f"Movies from india:\n {movies_from_india}")

df["date_added"]=pd.to_datetime(df["date_added"],errors="coerce")
print(df[["title","date_added"]].head())

df["year_added"]=df["date_added"].dt.year
print("Title added per year:",df["year_added"].value_counts().sort_index())

top_director=df["director"].value_counts().head(10)
print(top_director)

cast_series=df["cast"].dropna().str.split(",")
all_actors=cast_series.explode()
print("Top 5 actors: \n",all_actors.value_counts().head(5))


highest_release=df["release_year"].value_counts().idxmax()
print(highest_release)


title=df[df["title"].str.contains("Love",case=False,na=False)]
print(title["title"].head())

unique=print(df["director"].unique())


print(df.head())
# add coloumn content
df["content_age"]=2025-df["year_added"]

print("Sample of  content age/n",df[["title","year_added","content_age"]])

top_rating=df[df["type"]=="Movie"]["rating"].value_counts().idxmax()
print(f"Most common movie rating: {top_rating}") 

recent_tv=df[(df["type"]=="TV Show")&(df["year_added"]>2018)]
genre=recent_tv["listed_in"].dropna().str.split(",")
top_genres=genre.explode().value_counts().head()
print(top_genres)
