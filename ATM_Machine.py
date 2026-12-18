class ATMMachine:

    def __init__(self):
        self.pin1=1245
        self.customerName="shruthi"
        self.bankbalance=90000

    def check_balance(self,pin):
        if  pin==self.pin1:
            return self.bankbalance
        else:
            return  "wrong pin"

    def deposit(self,pin,amount):
            if amount>0:
                self.bankbalance+=amount
                return f"Deposited successfully. Balance: {self.bankbalance}"
            else:
                return "wrong amount"


    def withdraw(self,pin,amount):
            if amount>0 and amount<=self.bankbalance:
                self.bankbalance-=amount
                return f"Withdrawal successful. Balance: {self.bankbalance}"
            else:
                return "Invalid amount or insufficient balance"



a1=ATMMachine()
while True:
    chk=int(input("enter uh want 1: to deposit (or) 2: withdraw (or) 3: check_balance : (or) 4: to Exit: "))
    if chk==1:
        pin = int(input("enter your pin :"))
        if pin==a1.pin1:
            amount=int(input("enter your amount to deposit :"))
            print(a1.deposit(pin,amount))
        else:
            print("wrong pin")

    elif chk==2:
        pin = int(input("enter your pin :"))
        if pin==a1.pin1:
            amount=int(input("enter your amount to withdraw :"))
            print(a1.withdraw(pin,amount))
        else:
            print("wrong pin")
    elif chk==3:
            pin = int(input("enter your pin :"))
            print(a1.check_balance(pin))
    elif chk==4:
            break
    else:
        print("Invalid choice")












'''
Situation	                                      Use
Individual customer balance	                Instance variable
Individual customer PIN	                    Instance variable
Bank name (common)                      	Class variable
Deposit / Withdraw                      	Instance method
Display common bank details	                Class method
Initialize object details	                Constructor
'''