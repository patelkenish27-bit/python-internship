
try:
    number=int(input("Enter a number: "))
    print("The number is:",number)
except ValueError:
    print("Error: Invalid input. Please enter a valid integer.")
