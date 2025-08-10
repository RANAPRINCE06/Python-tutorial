from re import A


a={1,2,3}
#add
a.add(10)
print(a)

#update
a.update([4,5])
print(a)

#remove
a.remove(2)
print(a)

#discard
a.discard(2)
print(a)

#pop
a.pop()
print(a)

#clear
a.clear()
print(a)

#mathematical theory
A={1,2,3,4}
B={3,4,5,6}
#union
print(A|B)
print(A.union(B))

#intersection
print(A&B)
print(A.intersection(B))

#difference
print(A-B)
print(A.difference(B))

#Symmetric Difference
print(A^B)
print(A.symmetric_difference(B))
