class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def get_name(self):
        return self.__name
    def get_marks(self):
        return self.__marks
    def set_name(self, name):
        self.__name = name
    def set_marks(self, marks):
        self.__marks = marks

s1 = Student("kenish", 85)
print("Name:", s1.get_name())
print("Marks:", s1.get_marks())
s1.set_name("daksh")
s1.set_marks(90)
print("Updated Name:", s1.get_name())
print("Updated Marks:", s1.get_marks())
