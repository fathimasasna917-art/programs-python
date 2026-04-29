import pandas as pd 
data=pd.read_csv("data2.csv")
df=pd.DataFrame(data)
#print(df)
# print(df.info())
# print(df.head(10))
#print(df[["Last","First"]])
#print(df[df['Salary' ]==52000])
print(df.sort_values(by="Salary"))
