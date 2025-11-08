# Exercise 3: Triangle Check and Classification

# Ask the user to enter the lengths of the three sides
a = float(input("Enter the length of side A: "))
b = float(input("Enter the length of side B: "))
c = float(input("Enter the length of side C: "))

# Check the triangle inequality rule
if (a + b > c) and (a + c > b) and (b + c > a):
    print("\nThis is a valid triangle!")

    # Classify the type of triangle (extenstion of exercise)
    if a == b == c:
        print("It is an Equilateral triangle (all sides are equal).")
    elif a == b or b == c or a == c:
        print("It is an Isosceles triangle (two sides are equal).")
    else:
        print("It is a Scalene triangle (all sides are different).")

else:
    print("\nThese sides do not form a valid triangle.")
