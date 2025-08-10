import matplotlib.pyplot as plt
import pandas as pd
data={
    "Subject":["Maths","Physics","Chemistry","Biology"],
    "Marks":[90,85,90,85]
}
df=pd.DataFrame(data)
df.plot(x="Subject",y="Marks",kind="bar",color="cyan",legend=False)
plt.title("Subject wise Marks")
plt.ylabel("Score")
plt.savefig("matpanda.png",dpi=500)
plt.show()