import pandas as pd
data=[118,119,120,121,122,125,127,128,129,130,131,132,134,135,136,138,140,500,520,600]
df=pd.DataFrame(data,columns=['x'])
print(df)
y=df['x'].mean()
print(y)
sd=df['x'].std()
print(sd)
df['zscore']=(df['x']-y)/sd
print(df)
outliers=df[df['zscore'].abs()>2]
print(outliers)


