email=input("Enter your Email:")
if "@" in email and email.endswith(".com"):
    print("Valid email")
else:
    print("Invalid email")