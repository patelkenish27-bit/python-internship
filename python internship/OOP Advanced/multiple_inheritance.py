
class Father:
    def father_name(self):
        print("Father name is Narendrabhai")

class Mother:
    def mother_name(self):
        print("Mother name is Darshnaben")

class Child(Father, Mother):
    def child_name(self):
        print("Child name is Kenish")

c1 = Child()
c1.father_name()
c1.mother_name()
c1.child_name()
