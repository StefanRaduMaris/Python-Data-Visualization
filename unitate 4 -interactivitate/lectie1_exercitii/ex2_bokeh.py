

from bokeh.plotting import figure, show, output_file
from bokeh.models import ColumnDataSource, HoverTool

import pandas as pd

df = pd.read_csv("books.csv")

df["published_century"] = ((df["year_published"] - 1) // 100 + 1).astype("Int64")

avg_rating_by_century = (
    df.groupby("published_century")["rating"].mean().reset_index()
)

output_file("line_chart2.html")

# prepare data for Bokeh
source = ColumnDataSource(avg_rating_by_century)

# create figure
p = figure(title="Average Book Rating by Century",
           x_axis_label='Century',
           y_axis_label='Average rating',
           width=1000, height=600,
           tools="pan,wheel_zoom,box_zoom,reset,save")

# add hover
hover = HoverTool(tooltips=[
    ("Century", "@published_century"),
    ("Average rating", "@rating{0.00}")
])
p.add_tools(hover)

# draw line and dots
p.line(x='published_century', y='rating', source=source, line_width=2)
p.circle(x='published_century', y='rating', size=8, source=source, color="navy", alpha=0.6)

# show
show(p)

 