number=int(input("Enter a number: "))
while number>0:
    remainder=number%10
    print(remainder, end="")
    number=number//10
