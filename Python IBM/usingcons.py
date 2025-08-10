class Car:
    def __init__(self,model,year):
        self.model=model
        self.year=year
    
mycar=Car("Tesla",2025)
print(mycar.model,mycar.year)