num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
operation=input("Enter the operation (+, -, *, /): ")
if operation == "+":
    result=num1+num2
    print("The sum is:", result)
elif operation == "-":
    result=num1-num2
    print("The difference is:", result)
elif operation == "*":
    result=num1*num2
    print("The product is:", result)
elif operation == "/":
    if num2 != 0:
        result=num1/num2
        print("The quotient is:", result)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation. Please enter a valid operation (+, -, *, /).")