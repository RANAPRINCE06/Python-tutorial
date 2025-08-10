import pandas as pd
import numpy as np
s1=pd.Series([1,2,3],index=["a","b","c"])
s2=pd.Series([10,20,30],index=["b","c","d"])
print(s1+s2)