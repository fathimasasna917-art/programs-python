import pandas as pd
data=[10,12,14,15,18,20,22,100]
df=pd.DataFrame(data,columns=['x'])
# print(df)
y=df['x'].mean()
# print(y)
sd=df['x'].std()
# print(sd)
df['zscore']=(df['x']-y)/sd
# print(df)
outliers=df[df['zscore'].abs()>2]
print(outliers)
   

