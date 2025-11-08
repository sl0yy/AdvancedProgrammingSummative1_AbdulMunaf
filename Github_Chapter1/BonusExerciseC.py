# Exercise C: Calculator Function

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Can't divide by zero, bro."
    return a / b

def modulus(a, b):
    return a % b

while True:
    print("\n--- Simple Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus")

    choice = input("Choose an operation (1-5): ")

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice. Try again.")
        continue

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", add(a, b))
    elif choice == "2":
        print("Result:", subtract(a, b))
    elif choice == "3":
        print("Result:", multiply(a, b))
    elif choice == "4":
        print("Result:", divide(a, b))
    elif choice == "5":
        print("Result:", modulus(a, b))

    again = input("\nDo you want to perform another calculation? (Y/N): ").upper()
    if again != "Y":
        print("Alright, goodbye 👋")
        break
