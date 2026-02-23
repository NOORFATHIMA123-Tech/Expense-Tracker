import matplotlib.pyplot as plt

def monthly_trend(df):
    s = (-df[df.amount < 0].groupby("month")["amount"].sum()).reset_index()
    plt.figure()
    plt.plot(s["month"], s["amount"])
    plt.xticks(rotation=45)
    plt.title("Monthly Spend")
    plt.tight_layout()
    plt.show()

def category_donut(df, month):
    s = (-df[(df.amount < 0) & (df["month"] == month)]
         .groupby("category")["amount"]
         .sum())
    plt.figure()
    plt.pie(s.values, labels=s.index, wedgeprops={'width': 0.5})
    plt.title(f"Category Split — {month}")
    plt.tight_layout()
    plt.show()