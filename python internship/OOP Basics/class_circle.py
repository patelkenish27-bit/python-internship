class Circle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        a = 3.14 * self.radius * self.radius
        print("Area of Circle:", a)

    def circumference(self):
        c = 2 * 3.14 * self.radius
        print("Circumference of Circle:", c)


radius = float(input("Enter circle radius: "))

c1 = Circle(radius)

c1.area()
c1.circumference()