from analyze import fetch_frame
from plots import monthly_trend, category_donut

df = fetch_frame()

monthly_trend(df)
category_donut(df, df["month"].iloc[0])