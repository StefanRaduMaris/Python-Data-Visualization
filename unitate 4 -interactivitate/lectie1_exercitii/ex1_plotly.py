

import plotly.express as px
import pandas as pd

df = pd.read_csv("books.csv")

section_counts = df["section"].value_counts().reset_index()
section_counts.columns = ["section", "count"]

fig = px.pie(data_frame=section_counts, names="section", values="count", title="Number of books per section")

fig.show()


delivery_types = ['Standard', 'Express', 'Pickup']
orders = [180, 70, 50]

df=pd.DataFrame({
    'delivery_types':delivery_types,
    'orders':orders
}
)

fig2=px.pie(data_frame=df,names='delivery_types',values='orders',title='Number of order per dfelivery type')
fig2.show()