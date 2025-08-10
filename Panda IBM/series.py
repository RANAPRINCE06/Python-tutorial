import pandas as pd
s=pd.Series([10,20,30],index=["a","b","c"])
print(s["b"])
print(s.values)

#data frame 2D
data={"Name":["Prince","Rudra","Manan"],
      "Age":[19,19,18],
      "Score":[90,80,95]}
df=pd.DataFrame(data,index=["a","b","c"])
print(df)
print(df.head())

#data selection
print(df["Name"])

#row acess
print(df.iloc[1])#by index

print(df.loc[0])#by label

print(df.loc["a"])

#conditional filtering
print(df[df["Age"]>18])
print(df[df["Score"]>90])