# d=open("prince.txt","r")
# e=d.read()
# print(e)
# d.close()

# a=open("prince.txt","w")
# a.write("Hello world")
# a.close()

# a=open("prince.txt","a")
# a.write("\nCome to Python")
# a.close()

# open("rudra.txt","x")

#with keyword you dont want close the file
with open("prince.txt","r")as f:
    b=f.read()
    print(b)