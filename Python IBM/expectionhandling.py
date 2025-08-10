# x=10
# y=0
# print(x/y)
# zero division error

# try:
#     x=10/0
# except ZeroDivisionError:
#     print("You can't divided by zero.")
    
#Handling multiple exception
try:
    num=float(input("Enter a num:10"))
    
    print(10/num)
except ZeroDivisionError:
    print("Division by zero is not allowed")
except ValueError:
    print("Please enter a valid number")
finally:
    print("Code executed successfully")
    