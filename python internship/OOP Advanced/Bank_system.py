class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)
    def display_balance(self):
        print("Current Balance:", self.balance)

class SavingsAccount(BankAccount):
    def interest(self):
        print("Savings Account Interest = 5%")

class CurrentAccount(BankAccount):
    def overdraft(self):
        print("Current Account Overdraft = 10000")

s1 = SavingsAccount(5000)
c1 = CurrentAccount(10000)
print("Savings Account")
s1.deposit(2000)
s1.interest()
s1.display_balance()

print("\nCurrent Account")
c1.deposit(3000)
c1.overdraft()
c1.display_balance()
