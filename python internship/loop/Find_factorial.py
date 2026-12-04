number=int(input("Enter a number: "))
print("Factorial of", number, "is", end=" ")
factorial=1
for i in range(1, number+1):
    factorial=factorial*i
print(factorial)
