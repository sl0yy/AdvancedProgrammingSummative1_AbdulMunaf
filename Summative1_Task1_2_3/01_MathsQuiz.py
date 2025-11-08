import random

# First function is to display the menu 

def displayMenu():
    print("\nDIFFICULTY LEVEL")
    print("1. Easy")
    print("2. Moderate")
    print("3. Advanced")

    while True:

        try:
            Level =int(input("Select difficulty Level (1-3):"))
            if Level in [1, 2, 3]:
                return Level
            else:
                print("invalid choice. Please Enter a valid Number 1, 2 or 3.")
        except ValueError:
            print("Please enter a number from (1-3)")

# This Section is to generate a random integar based on difficulty

def randomInt(level):
    if level == 1:
        return random.randint(1,9)  ## 1 is for easy so simple math
    if level == 2:
        return random.randint(10,99) ## 2 is for moderate so intermidiate math
    if level == 3:
        return random.randint(1000,9999) ## 3 is for advanced so advanced math
    
# Function 3: decide operation 

def decideOperation():
    return random.choice(['+','-'])

# function 4: display problem and get user answer 
def displayProblem(num1, num2, operation):
    question = f"{num1} {operation} {num2} = "
    while True:
        try:
            answer = int(input(question))
            return answer
        except ValueError:
            print("Please enter a valid number.")

# function 5 check correctness

def isCorrect(user_answer, correct_answer, attempt):
    if  user_answer == correct_answer:
        if attempt == 1:
            print("Correct on the first try! (+10 points)")
            return 10
        else:
            print("Correct on the second try! (+5 points)")
            return 5
        
    else:
        print(" Incorrect.")
        return 0
    
# function 6 display the final results 

def displayResults(score):
    print("\n--- Quiz Finished ---")
    print(f"Your Score is: {score/100}")

    if score >= 90:
        grade= "A+"
    elif score >= 80:
        grade= "A"
    elif score >= 70:
        grade= "B"
    elif score >=60:
        grade= "C"
    else:
        grade= "F you failed HAHAHAHA"
    
    print(f"Your grade: {grade}")

# --- Main Game Logic ---
def playQuiz():
    level = displayMenu()
    score = 0

    for i in range(1, 11):
        print(f"\nQuestion {i}:")
        num1 = randomInt(level)
        num2 = randomInt(level)
        operation = decideOperation()

        # Calculate the correct answer
        if operation == '+':
            correct_answer = num1 + num2
        else:
            correct_answer = num1 - num2

        # First attempt
        user_answer = displayProblem(num1, num2, operation)
        points = isCorrect(user_answer, correct_answer, 1)

        # Second attempt if wrong
        if points == 0:
            user_answer = displayProblem(num1, num2, operation)
            points = isCorrect(user_answer, correct_answer, 2)

        score += points

    displayResults(score)

#  Run the program 
while True:
    playQuiz()
    again = input("\nWould you like to play again? (y/n): ").lower()
    if again != 'y':
        print("Thanks for playing! Goodbye 👋")
        break



