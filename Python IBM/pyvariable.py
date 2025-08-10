#scope of var
#Global scope
name='Prince'
def hi():
 print(name)
hi()#functon call
print(name)

#local scope
def hello():
  x=20
  print(x)
hello()#function call
#print(x)