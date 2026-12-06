import os
import pandas as pd
import plotly.express as px

os.makedirs("static/animations", exist_ok=True)

df = pd.read_csv("data/T1.csv")

df = df.head(100)

df["Frame"] = range(len(df))

fig1 = px.line(
    df,
    x="Frame",
    y="LV ActivePower (kW)",
    animation_frame="Frame",
    title="Power Output Trend"
)

fig1.write_html("static/animations/animation1.html")

fig2 = px.scatter(
    df,
    x="Wind Speed (m/s)",
    y="LV ActivePower (kW)",
    animation_frame="Frame",
    color="Wind Speed (m/s)",
    title="Wind Speed vs Power Output"
)

fig2.write_html("static/animations/animation2.html")

print("Animations Created")