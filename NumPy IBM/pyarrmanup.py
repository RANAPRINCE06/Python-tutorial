#array manipulation
import numpy as np

x=np.array([[1,2,3],[4,5,6]])
#indexing and slicing
print(x[1,1])
print(x[:,1])
print(x[:,2])

#Reshape
print(x.reshape(3,2))
#flatten
print(x.flatten())
#transpose
print(x.T)
