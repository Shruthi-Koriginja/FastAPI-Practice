class BankAccount:
    def __init__(self,Account_Number,Account_Holder,Balance):
        self.Account_Number = Account_Number
        self.Account_Holder = Account_Holder
        self.Balance = Balance

    def deposit(self,amount):
        if amount>0:
            self.Balance+=amount
            return f"Deposited successfully current balance is {self.Balance}"
        else:
            return "Balance should be positive"
    def withdraw(self,amount):
        if  amount > 0 and amount<=self.Balance:
            self.Balance-=amount
            return f"Withdrad successfully current balance is {self.Balance}"
        else:
            return "Insufficient Balance"
    def check_Balance(self):
        return self.Balance

class SavingsAccount(BankAccount):
    def calculate_savings(self,intrest):
        intrest=super().check_Balance()*intrest/100
        return intrest

class Current_account(BankAccount):
    def business_transactions(self):
        return super().check_Balance()



c1=SavingsAccount("C1","C1",100)
c2=Current_account("C2","C2",100)
print(c1.deposit(100))
print(c1.check_Balance())
print(c2.withdraw(25))
print(c2.check_Balance())
print(c1.calculate_savings(200))
print(c1.check_Balance())
print(c2.business_transactions())