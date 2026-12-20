
class bankaccount:

    def __init__(self, old_balance=0):
        self.old_balance = old_balance

    def deposit(self):
        amount = int(input("Enter deposit amount: "))
        self.old_balance = self.old_balance + amount
        print("Deposit amount =", amount)
        print("Current balance =", self.old_balance)

    def withdraw(self):
        amount = int(input("Enter withdraw amount: "))

        if amount <= self.old_balance:
            self.old_balance = self.old_balance - amount
            print("Withdraw amount =", amount)
            print("Current balance =", self.old_balance)
        else:
            print("Insufficient balance")


account_info = bankaccount(old_balance=10000)

opration = input("Enter the operation (deposit/withdraw): ")

if opration == "deposit":
    account_info.deposit()

elif opration == "withdraw":
    account_info.withdraw()

else:
    print("Invalid operation")
