import pandas as pd

df = pd.DataFrame({
    "Name": ["John", "Emma", "Alex"],
    "Marks": [85, 92, 78]
}, index=["a", "b", "c"])

print(df.loc["c"])