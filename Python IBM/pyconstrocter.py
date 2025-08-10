class Vehicle:
    def __init__(self,brand):
        self.brand=brand
        
class Car(Vehicle):
    def __init__(self, brand,modal):
        super().__init__(brand)
        self.modal=modal
        
c=Car("Toyota","camry")
print(c.brand,c.modal)
        