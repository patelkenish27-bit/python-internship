file1 = input("Enter the first file name: ")
with open(file1, "r") as f1:
    data1 = f1.read()
file2 = input("Enter the second file name: ")
with open(file2, "r") as f2:
    data2 = f2.read()

file3 = input("Enter the third file name to store merged data: ")

with open(file3, "w") as file3:
    file3.write(data1 + "\n" + data2)

print("Two files merged successfully")
