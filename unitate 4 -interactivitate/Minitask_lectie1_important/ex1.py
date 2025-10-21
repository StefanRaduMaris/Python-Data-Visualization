

import pandas as pd
import plotly.express as px

df = pd.read_csv("online_store_ratings_through_years.csv")

df["date"] = pd.to_datetime(df["date"])
df["year"] = df["date"].dt.year

avg_rating_by_year = df.groupby("year")["rating"].mean().reset_index()

fig = px.line(avg_rating_by_year,
              x="year",
              y="rating",
              markers=True,
              title="Average Product Rating by Year",
              labels={"year": "Year", "rating": "Average Rating"})

fig.update_layout(yaxis_range=[1.0, 5.0])

fig.update_traces(hovertemplate='Year: %{x}<br>Avg Rating: %{y:.2f}')

fig.show()