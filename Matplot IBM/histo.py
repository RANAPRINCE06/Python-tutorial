import matplotlib.pyplot as plt
import numpy as np
data=np.random.randn(500)
plt.hist(data,bins=30,color="cyan",edgecolor='Black')
plt.title("Histagra, of random data")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.savefig("histo.png",dpi=350)
plt.show()