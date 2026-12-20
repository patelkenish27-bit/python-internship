class Student:

    def __init__(self, name, sub1, sub2, sub3):
        self.name = name
        self.sub1 = sub1
        self.sub2 = sub2
        self.sub3 = sub3

    def average(self):
        avg = (self.sub1 + self.sub2 + self.sub3) / 3
        print("Student Name:", self.name)
        print("Average Marks:", avg)


name = input("Enter student name: ")

sub1 = int(input("Enter marks of subject 1: "))
sub2 = int(input("Enter marks of subject 2: "))
sub3 = int(input("Enter marks of subject 3: "))

s1 = Student(name, sub1, sub2, sub3)

s1.average()