import pandas as pd
df=pd.DataFrame({
    "fruits":["apple","orange","banana","graphe","lemon"],
    "stock":[3,4,6,7,8],
    "price":[100,120,60,145,170]

})
#print(dfprint(df["fruits"])
#print(df["stock"])
#print(df["price"].max())
#print(df["price"].min())
print(df.describe())