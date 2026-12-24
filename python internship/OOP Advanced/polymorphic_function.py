class Circle:
    def area(self):
        r = 5
        print("Area of Circle =", 3.14 * r * r)

class Rectangle:
    def area(self):
        l = 10
        b = 5
        print("Area of Rectangle =", l * b)

class Triangle:
    def area(self):
        h = 10
        b = 5
        print("Area of Triangle =", 0.5 * b * h)

def calculate_area(shape):
    shape.area()
c1 = Circle()
r1 = Rectangle()
t1 = Triangle()
calculate_area(c1)
calculate_area(r1)
calculate_area(t1)
