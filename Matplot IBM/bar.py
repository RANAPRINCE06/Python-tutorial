import matplotlib.pyplot as plt
categories=['A','B','C','D']
values=[10,24,36,18]
plt.bar(categories,values,color="Skyblue")#barh ---hori
plt.title("Bar char example")
plt.savefig("bar.png",dpi=350)
plt.show()