lis1=["kenish","daksh","jay","krishna"]
try:
    index=int(input("Enter the index of the element you want to access: "))
    print("The element at index",index,"is:",lis1[index])
except IndexError:
    print("Error: Index out of range. Please enter a valid index.")