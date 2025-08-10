
import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y1=[1,4,9,16,25]
y2=[25,16,9,4,1]
plt.plot(x,y1,label="Asscending",color="Blue",marker="*",linestyle="--")
plt.plot(x,y2,label="Descending",color="Green",marker="d",linestyle="--")
plt.title("Two line Plots")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.grid(True)
plt.savefig("multiple.png",dpi=1320)
plt.show()