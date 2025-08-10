#while
count=1
while count<=5:
    print(count)
    count+=1
    
#for
for i in range(1,6):
    print("op for loop",i)
    
#print string
for letter in "Hello":
    print(letter)

#break
for i in range(1,10):
  if i==5:
      break
  print("Break op is",i)
  
#continue
for i in range(1,6):
    if i==3:
        continue
    print(i)
    