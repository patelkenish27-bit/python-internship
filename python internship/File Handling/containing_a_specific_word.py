filename = input("Enter file name: ")
word = input("Enter word to search: ")
try:
    with open(filename, "r") as file:
        for line in file:
            if word in line:
                print(line)

except FileNotFoundError:
    print("File not found")
