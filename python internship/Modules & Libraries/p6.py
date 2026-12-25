from shapes import circle, rectangle

r = float(input("Enter circle radius: "))
print("Circle Area:", circle.area(r))
print("Circle Circumference:", circle.circumference(r))
l = float(input("Enter rectangle length: "))
b = float(input("Enter rectangle breadth: "))

print("Rectangle Area:", rectangle.area(l, b))
print("Rectangle Perimeter:", rectangle.perimeter(l, b))