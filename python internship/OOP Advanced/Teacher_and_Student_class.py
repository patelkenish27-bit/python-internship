class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")

class Student(Person):
    def study(self):
        print("Student is studying")

print("Enter Teacher Details:")
t_name = input("Enter teacher name: ")
t_age = int(input("Enter teacher age: "))

print("\nEnter Student Details:")
s_name = input("Enter student name: ")
s_age = int(input("Enter student age: "))

t1 = Teacher(t_name, t_age)
s1 = Student(s_name, s_age)

print("\nTeacher Details:")
t1.display()
t1.teach()

print("\nStudent Details:")
s1.display()
s1.study()
