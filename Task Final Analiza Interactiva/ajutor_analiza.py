import pandas as pd
import plotly.express as px

df=pd.read_csv('PDV5_05-Task_5-netflix_dataset.csv')


print(df.columns)



# movie_mask=(df['type']=='MOVIE')
# movie_df=df[movie_mask]
# filter_movie_df=movie_df.filter(items=['title', 'release_year',
#        'age_certification', 'runtime', 'genres', 'production_countries',
#        'imdb_score', 'imdb_votes', 'tmdb_popularity',
#        'tmdb_score']
#       ).reindex()
# print(filter_movie_df.head(5))

# show_mask=(df['type']=='SHOW')
# show_df=df[show_mask]
# filter_show_df=show_df.filter(items=['title', 'release_year',
#        'age_certification', 'runtime', 'genres', 'production_countries',
#        'seasons', 'imdb_score', 'imdb_votes', 'tmdb_popularity',
#        'tmdb_score'],
#       ).reindex()
# print(filter_show_df.head(5))


unique_genre_list=[]
all_genre=[]
for list in df['genres']:
    all_genre.append(list) 
all_genre=str(all_genre)
new_genre=all_genre.replace("'","").replace('[','').replace(']','').replace(' ','').replace('"','').split(sep=',')
for i in new_genre:
    if i in unique_genre_list:
        pass
    else:
        unique_genre_list.append(i)
x=unique_genre_list.pop(" ")

print(x)

group=df.groupby('genres').agg(
    avg_rating=('imdb_score','mean')
)

print(group)