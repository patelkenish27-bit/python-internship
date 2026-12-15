filename=input("enter the file name :")
with open(filename, "r") as file:
    data=file.read()
    words=data.split()

    for word in set(words):
        print(word, ":", words.count(word))

    file.close()
