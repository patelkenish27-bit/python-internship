class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        a = self.length * self.width
        print("Area of Rectangle:", a)

    def perimeter(self):
        p = 2 * (self.length + self.width)
        print("Perimeter of Rectangle:", p)


length = int(input("Enter length: "))
width = int(input("Enter width: "))

r1 = Rectangle(length, width)

r1.area()
r1.perimeter()