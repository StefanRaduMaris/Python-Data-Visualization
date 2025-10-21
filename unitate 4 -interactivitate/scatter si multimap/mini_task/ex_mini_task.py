import pandas as pd
import plotly.graph_objects as go

df = pd.read_csv("student_performance_data.csv")
fig = go.Figure()

features = ["study_hours", "missed_classes", "sleep_hours", "shoe_size"]

# hover data
hover_text = df.apply(lambda row:
                      f"<b>Study hours: {row['study_hours']:.2f}</b><br><br>"
                      f"Missed classes: {row['missed_classes']}<br>"
                      f"Sleep hours: {row['sleep_hours']:.2f}<br>"
                      f"Shoe size: {row['shoe_size']}<br>"
                      f"Grade: {row['grade']:.2f}<br>", axis=1)

# create trace (plot) for each feature
for i, feature in enumerate(features):
    fig.add_trace(go.Scatter(
        x=df[feature],
        y=df["grade"],
        mode="markers",
        hovertext=hover_text,
        hoverinfo="text",
        name=feature,
        visible=(i == 0)    # only first trace will be visible
))

# create buttons
buttons = []
for i, feature in enumerate(features):
   visibility = [j == i for j in range(len(features))]
   buttons.append(dict(
        label=feature,
        method="update",
        args=[
              {"visible": visibility},
              {
                "title": {"text": f"Grade vs {feature}"},
                "xaxis": {"title": {"text": feature}}
              }
            ]
   ))

# add menu and configure
fig.update_layout(
     updatemenus=[dict(
          type="dropdown",
          direction="down",
          buttons=buttons,
          x=1.15,
          y=0.9
    )],
    title=f"Grade vs {features[0]}",
    xaxis_title=features[0],
    yaxis_title="Grade",
    showlegend=False
)

fig.show()