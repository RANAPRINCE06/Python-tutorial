from cProfile import label
import matplotlib.pyplot as plt
sizes=[30,40,15,15]
labels=['Python','Java','C++','JavaScript']
plt.pie(sizes,labels=labels,autopct='%1.1f%%',startangle=90)
plt.title("Programig language Usage")
plt.axis('equal')
plt.savefig("pie.png",dpi=350)
plt.show()