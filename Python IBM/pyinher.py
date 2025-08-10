class Animal:
    def speak(self):
        print("Animal speaks")
    def eat(self):
        print("Animal eats")
        
class Dog(Animal):
    def bark(self):
        print("Dog barks")
        
d=Dog()
d.speak()#inherited methods
d.bark()#child own method
d.eat()#inherited method