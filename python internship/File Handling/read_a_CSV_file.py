filename = input("Enter the file name: ")

with open(filename, "r") as file:
    data = file.read()
    print(data)
