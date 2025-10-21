

import pandas as pd
import plotly.express as px

df=pd.read_csv('PDV5_04-Task_4-online_store_data.csv')
# print(df.columns)
mask=df['category'].isin(['Laptops','Tablets','Smartphones'])
df=df[mask]

group_df=df.groupby('brand').agg(
    unit_sold=('quantity_sold','sum'),
    total_revenue=('revenue','sum'),
    total_number_of_ratings=('num_of_ratings','sum'),
    total_ranting=('rating','mean'),
).reset_index()

print(group_df)