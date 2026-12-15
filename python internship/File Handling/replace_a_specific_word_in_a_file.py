filename = input("Enter file name: ")
try:
    with open(filename, "r") as file:
        data = file.read()
    old_word = input("Enter word to replace: ")
    new_word = input("Enter new_word: ")
    data = data.replace(old_word, new_word)

    with open(filename, "w") as file:
        file.write(data)
    print("Word replaced successfully")
except FileNotFoundError:
    print("File not found")
