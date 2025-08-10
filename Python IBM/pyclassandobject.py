class Student:
    def __init__(self,name,age):
        self.name=name #attribute
        self.age=age #attribute
        
    def hi(self): #method
        print(f"Hi i'm {self.name} and i'm {self.age} year old.")

#object creation
p1=Student("Prince",19)        

#function call
p1.hi()