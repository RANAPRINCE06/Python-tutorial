from ast import Break
import random
bank_password="prince1806"
while True:
    password_input=input("Enter your bank account password (or type 'exit to quit'):\n")
    if password_input.lower()=="exit":
        print("Exited.Stay safe!")
        break
    if password_input==bank_password:
        print("Password correct!!✅")
        
        #generate otp
        otp=''.join([str(random.randint(0,9))for _ in range(6)])
        print("Your otp is:",otp)
        
        #verify otp
        entered_otp=input("Enter the OTP recived\n")
        if entered_otp==otp:
            print("Login Successfully")
        else:
            print("Invalid input❌")
            break
    else:
        print("Incorrect password❌ Try again.\n")