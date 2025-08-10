#tuples
# accesing tuple element
person=("Rudra","Dhariya","Manan","Prince")
print(person[1])
print(person[-2])

#tuple operations
#length
print(len(person))

#concatenation
a=(1,2)
b=(3,4)
print(a+b)
print(a,b)
# print(10+"10")it's gives the error
name="Prince"
lname="Rana"
print(name+lname)
print(name,lname)

#repeation
print(a*4)

#tuple methods
#count
x=(1,2,2,3,4)
print(x.count(2))

#index
print(x.index(3))

#tuple unpacking
person1=("Rudra",19,"Devloper")
name,age,profession=person1
print(name)
print(age)
print(profession)
