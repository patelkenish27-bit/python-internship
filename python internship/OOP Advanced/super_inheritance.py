class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Student(Person):
    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.marks = marks
    def display(self):
        super().display()
        print("Marks:", self.marks)


name = input("Enter student name: ")
age = int(input("Enter student age: "))
marks = int(input("Enter student marks: "))

s1 = Student(name, age, marks)
print("\nStudent Details:")
s1.display()
