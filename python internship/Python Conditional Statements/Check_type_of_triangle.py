equilateral=int(input("Enter the length of the first side of the triangle: "))
isosceles=int(input("Enter the length of the second side of the triangle: "))
scalene=int(input("Enter the length of the third side of the triangle: "))
if equilateral == isosceles == scalene:
    print("The triangle is an equilateral triangle.")
elif equilateral == isosceles or isosceles == scalene or equilateral == scalene:
    print("The triangle is an isosceles triangle.")
else:
    print("The triangle is a scalene triangle.")
