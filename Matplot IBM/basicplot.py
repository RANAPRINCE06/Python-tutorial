import matplotlib.pyplot as plt
 
x=[1,2,3,4,5]
y=[10,15,13,18,16]
plt.plot(x,y,color="Black",marker="o",linestyle="--",linewidth=3)
plt.title("Basic line plot")
  
plt.title("Basic line plot")

plt.xlabel("x-axis")
plt.ylabel("y-axis")

plt.grid(True)
plt.savefig("basicplot.png",dpi=500)
plt.show()