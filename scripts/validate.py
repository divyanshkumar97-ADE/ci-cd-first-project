import pandas as pd

df = pd.read_csv("data/sales.csv")

if df.isnull().sum().sum() == 0:
    print("Data looks good ✅")
else:
    print("Missing values found ❌")
    