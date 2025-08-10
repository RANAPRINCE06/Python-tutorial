import pandas as pd
import numpy as np
df=pd.DataFrame({
      "Name":["Prince","Rudra",None,"Mahim"],
      "Marks":[90,80,np.nan,95]})
print(df)
print(df.isnull())
print(df.notnull())
print(df.dropna())
df.fillna("Manan",inplace=True)
print(df)