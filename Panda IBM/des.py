#stats
#describe
import pandas as pd
df=pd.DataFrame({
      "Name":["Prince","Rudra","Manan","Mahim"],
      "Marks":[90,80,90,95],
      "Grade":["A","B","A","A"]})

print(df.describe())
print(df.mean(numeric_only=True))
print(df.groupby("Grade").mean(numeric_only=True))

