# Exercise 5: Continue

count = 0  # to keep track of how many times the loop runs

answer = input("Would you like to continue? (Y/N): ").upper()

while answer == "Y":
    count += 1
    print(f"Loop number {count} executed.")
    answer = input("Would you like to continue? (Y/N): ").upper()

print(f"\nThe loop was executed {count} time(s).")
print("Program ended.")
