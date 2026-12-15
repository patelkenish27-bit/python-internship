filename = input("Enter the file name: ")
with open(filename, "w") as file:
    n = int(input("How many sentences do you want to write? "))
    for i in range(n):
        sentence = input("Enter sentence: ")
        file.write(sentence + "\n")
print("All sentences saved successfully")
