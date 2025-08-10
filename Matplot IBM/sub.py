import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y=[5,6,7,8,9]
plt.subplot(1,2,1)#1 row,2 col,1st plot
plt.plot(x,y)
plt.subplot(1,2,2)#1 row,2 col,2nd plot
plt.bar(x,y)
plt.tight_layout()
plt.savefig("sub.png",dpi=350)
plt.show()