#common string methods
#lowercase



text="Hello World"
print(text.lower())
print(text.upper())
print(text.title())

b="    hello world     "
print(b.strip())

#replace
c="car"
print(c.replace("c","d"))

#split
d="a,b,c,d"
print(d.split())

#join(lists)
words=['Hello','World']
print(words)
print(" ".join(words))

#find(sub)
x="Python"
print(x.find("th"))

print(x.count("n"))

#startswith
print(x.startswith("Py"))

#ends with
filename="demp.py"
print(filename.endswith(".py"))

#string formate
#with out
name1="Vishal"
age=20
print(name1,age)
#print(name+age)

#with formate
# print(f"My name is {name1} and i am {age} year old")

#formate
print("My name is {} and i am {} year old")