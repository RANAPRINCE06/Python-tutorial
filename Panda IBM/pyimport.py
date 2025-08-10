import pandas as pd
df=pd.DataFrame({
      "Name":["Prince","Rudra","Manan","Mahim"],
      "Marks":[90,80,90,95],
      "Grade":["A","B","A","A"]})
#csv
df.to_csv("student.csv",index=False)
df=pd.read_csv("student.csv")
print(df)

#excel
df.to_excel("student.xlsx",index=False)
df=pd.read_excel("student.xlsx")
print(df)

#json
df.to_json("student.json")
df=pd.read_json("student.json")
print(df)