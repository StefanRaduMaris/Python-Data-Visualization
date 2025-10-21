

import pandas as pd
import plotly.express as px

df_books = pd.read_csv("books.csv")

fig = px.histogram(
    data_frame=df_books,
    x="rating",
    color='section',
    marginal="box",
    hover_data=["title", "author", "rating", "ratings_count"],
    title="Distribution of Book Ratings"
)

fig.update_layout(
    xaxis_title="Rating",
    yaxis_title="Books (No.)",
    xaxis_range=[0, 5],
    bargap=0.1
    
)

fig.show()