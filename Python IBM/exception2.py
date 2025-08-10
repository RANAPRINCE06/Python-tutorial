try:
    num=float(input("Enter the numeratir:"))
    den=float(input("Enter the denomunator:"))
    res=num/den
    print("Result is:",res)
except ZeroDivisionError:
    print("Division by zero is not valid.")
    
except ValueError:
    print("Please enter valid number")
    
except Exception as e:
    print("An unxecepted error oocured",e)
    
finally:
    print("Program executed Successfully")