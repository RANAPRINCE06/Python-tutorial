class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
    def get_balance(self):
        return self.__balance
    
#main pgm
initial_balance=float(input("Enter initial balance:"))
deposit_amount=float(input("Enter amount to deposit:"))

acct=BankAccount(initial_balance)
acct.deposit(deposit_amount)

print("Current balance is:",acct.get_balance())
        