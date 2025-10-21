import pandas as pd
import plotly.express as px

df = pd.read_csv("books.csv")

fig = px.scatter(df,
                 x="page_count",
                 y="rating",
                 title="Rating vs Page Count",
                 trendline="ols",
                 hover_name='title',
                 hover_data=["author", "genre", "ratings_count", "year_published", "page_count", "price", "language"])

fig.show()