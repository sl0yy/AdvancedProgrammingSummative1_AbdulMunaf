# Exercise 1: User Input Output

print("Hello, user!")
name = input("What is your name?\n")
age = int(input("What is your age?\n"))

print("It is good to meet you,", name.title())
print("The length of your name is:")
print(len(name))
print(f"You will be {age + 1} in a year.")
