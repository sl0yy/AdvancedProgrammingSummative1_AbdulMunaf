# Exercise 12: Area Function

import math

def area_square():
    side = float(input("Enter the length of a side: "))
    print("Area of square:", side * side)

def area_circle():
    radius = float(input("Enter the radius: "))
    print("Area of circle:", math.pi * radius ** 2)

def area_triangle():
    base = float(input("Enter the base: "))
    height = float(input("Enter the height: "))
    print("Area of triangle:", 0.5 * base * height)

print("1: Area of a Square")
print("2: Area of a Circle")
print("3: Area of a Triangle")

choice = input("Choose an option (1/2/3): ")

if choice == "1":
    area_square()
elif choice == "2":
    area_circle()
elif choice == "3":
    area_triangle()
else:
    print("Invalid choice.")
