balance= 8000
withdrawal_amount= int(input("Enter the amount you want to withdraw: "))
if withdrawal_amount > balance:
    print("Insufficient balance. You cannot withdraw more than your current balance.")
elif withdrawal_amount <= 0:
    print("Invalid withdrawal amount. Please enter a positive value.")
else:
    balance -= withdrawal_amount
    print("Withdrawal successful. Your new balance is:", balance)
    