class BankAccount:
    def __init__(self,balance):
        self.balance=balance
        
    def deposit(self,amount):
        self.balance+=amount
        print("Deposited:",amount)
        
    def withdraw(self,amount):
        if amount>self.balance:
            raise ValueError("Insuffient funds")
        self.balance-=amount
        print("Withdraw:",amount)
    
    def get_balance(self):
        return self.balance
    
    #main program
try:
    balance=float(input("Enter initial balance:"))
    account=BankAccount(balance)
    amount=float(input("Enter amount to withdraw:"))
    account.withdraw(amount)
    
except ValueError as e:
    print("Error",e)
else:
    print("Transition successfully")
    print("Reamaing Balance:",account.get_balance())
finally:
    print("Thanks you visit again!!!")    
        