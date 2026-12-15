try:
    num1=int(input("Enter the first number: "))
    num2=int(input("Enter the second number: "))
    result=num1/num2
    print("The result is:",result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid input. Please enter a valid integer.")
finally:
    print("Execution completed.")