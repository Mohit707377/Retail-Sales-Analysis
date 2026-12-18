import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
df=pd.read_csv(Path(__file__).parents[1]/"data/dataset.csv", parse_dates=["Order_Date"])
print("Rows/columns:", df.shape)
print("Missing values:\n", df.isna().sum())
print("Duplicate IDs:", df["Order_ID"].duplicated().sum())
print("Sales, profit:", df["Sales"].sum(), df["Profit"].sum())
print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False))
df.groupby(df["Order_Date"].dt.to_period("M"))["Sales"].sum().plot(marker="o", title="Monthly Sales")
plt.tight_layout(); plt.savefig("monthly_sales.png", dpi=150)
