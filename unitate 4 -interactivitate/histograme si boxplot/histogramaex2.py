import pandas as pd
import plotly.express as px

df_books = pd.read_csv("online_store_order_items.csv")

fig = px.histogram(
    df_books,
    x="order_value",
    color="category",
    marginal="box",
    hover_data=["category", "order_value"],
    title="Order Values Distribution Per Category"
)

fig.update_layout(
    xaxis_title="Order Value (€)",
    yaxis_title="Orders (No.)",
    bargap=0.1
)

fig.show()

