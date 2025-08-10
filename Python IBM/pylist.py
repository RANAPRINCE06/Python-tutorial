#list
# x=10
# print(type(x))

#syntax
#list operations
fruits=["apple","banana","kiwi"]
print(fruits[2])
print(fruits)
#negative
print(fruits[-2])
#modify list
fruits[1]='orange'
print(fruits)
#append
fruits.append("cherry")
print(fruits)
#insert(index,item)
fruits.insert(1,"Grapes")
print(fruits)
#remove
fruits.remove("orange")
print(fruits)
#pop
fruits.pop()
print(fruits)

fruits.pop(1)
print(fruits)
#clear
fruits.clear()
print(fruits)

#extend
a=[1,2,3,4]
b=[5,6]
b.extend(a)
print(b)
