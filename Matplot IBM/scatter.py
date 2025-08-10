import matplotlib.pyplot as plt
x=[5,7,8,7,2,17,2,9]
y=[99,86,87,88,100,86,103,87]

plt.scatter(x,y,color="#000080")
plt.title("Scatter Plot Example")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.savefig("Scatter.png",dpi=500)
plt.show()