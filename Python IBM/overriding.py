class parent:
    def show(self):
        print("Parent's method")
        
class Child(parent):
    def show(self):
        print("Child method")
        
obj=Child()
obj.show()
 