import pandas as pd
data={
    "Name":["Prince","Rudra","Manan"],
    "Age":[19,19,18],
}
df=pd.DataFrame(data)
print(df)
#new coulmn
df["Marks"]=[80,95,90]
print(df)

#rename coulmn
df.rename(columns={"Name":"Student Name"},inplace=True)
print(df)

#drop coulmn
df.drop("Age",axis=1,inplace=True)
print(df)