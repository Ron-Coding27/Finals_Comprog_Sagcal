import os
import numpy as np
import plotly.graph_objects as go

os.makedirs("static/animations", exist_ok=True)

# Animation 1
frames = []

x = list(range(100))

for i in range(1, 101):
    frames.append(
        go.Frame(
            data=[
                go.Scatter(
                    x=x[:i],
                    y=[2000 + np.sin(j/10)*800 for j in x[:i]],
                    mode="lines",
                    line=dict(color="blue", width=4)
                )
            ]
        )
    )

fig = go.Figure(
    data=[
        go.Scatter(
            x=[0],
            y=[2000],
            mode="lines",
            line=dict(color="blue", width=4)
        )
    ],
    frames=frames
)

fig.update_layout(
    title="Turbine Power Output Trend",
    updatemenus=[
        {
            "type":"buttons",
            "buttons":[
                {
                    "label":"Play",
                    "method":"animate",
                    "args":[None]
                }
            ]
        }
    ]
)

fig.write_html("static/animations/animation1.html")

# Animation 2
frames2=[]

for i in range(1,101):
    frames2.append(
        go.Frame(
            data=[
                go.Scatter(
                    x=x[:i],
                    y=[50 + np.cos(j/8)*8 for j in x[:i]],
                    mode="markers+lines",
                    marker=dict(size=8,color="red")
                )
            ]
        )
    )

fig2=go.Figure(
    data=[
        go.Scatter(
            x=[0],
            y=[50],
            mode="markers+lines",
            marker=dict(size=8,color="red")
        )
    ],
    frames=frames2
)

fig2.update_layout(
    title="Nacelle Temperature Trend",
    updatemenus=[
        {
            "type":"buttons",
            "buttons":[
                {
                    "label":"Play",
                    "method":"animate",
                    "args":[None]
                }
            ]
        }
    ]
)

fig2.write_html("static/animations/animation2.html")

print("Animations Created Successfully")