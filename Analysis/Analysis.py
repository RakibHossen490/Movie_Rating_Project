import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('movie_ratings_dataset.csv')
print(df.head(10))
popularGener=df.groupby('Genre')['Audience'].mean().sort_values(ascending=False)
print("Popularity Of Genre : \n",popularGener)
top_genre=popularGener.index[0]
print('Most Popular Genre is : ',top_genre)

yearly_avg_rating=df.groupby('Year')['Rating'].mean().sort_values(ascending=False)
print("Avarage Rating : \n",yearly_avg_rating)

top_Year=yearly_avg_rating.index[0]
print('Most Rating Year is : ',top_Year)

top_10_movies=df.sort_values(by='Rating',ascending=False).head(10)
print("Top 10 Movies is : \n",top_10_movies[['Name','Rating']])

# For Graphinig  By Year and Rating

yearly_avg_rating=df.groupby('Year')['Rating'].mean()

plt.figure(figsize=(10,6))
plt.plot(yearly_avg_rating.index,yearly_avg_rating.values,marker='o',color='orange')
plt.title("Yearly Avarage Movie Ratings")
plt.xlabel("Year")
plt.ylabel("Avarage Rating")
plt.grid(True)
plt.show()