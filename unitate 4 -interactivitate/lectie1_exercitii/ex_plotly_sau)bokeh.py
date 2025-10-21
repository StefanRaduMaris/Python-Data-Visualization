

import pandas as pd
import plotly.express as px

df = pd.read_csv("books.csv")

df["published_century"] = ((df["year_published"] - 1) // 100 + 1).astype("Int64")

avg_rating_by_century = (
    df.groupby("published_century")["rating"].mean().reset_index()
)

fig = px.line(avg_rating_by_century,
              x="published_century",
              y="rating",
              markers=True,
              title="Average Book Rating by Century",
              labels={"published_century": "Century", "rating": "Average Rating"})

fig.update_traces(hovertemplate='Century: %{x}<br>Avg Rating: %{y:.2f}')

fig.show()