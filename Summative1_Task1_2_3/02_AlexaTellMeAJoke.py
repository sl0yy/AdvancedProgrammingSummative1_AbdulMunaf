import random

#  Function to load jokes from a file 
def load_jokes(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            jokes = file.readlines()
            return [j.strip() for j in jokes if j.strip()]  # remove empty lines
    except FileNotFoundError:
        print("Error: randomJokes.txt not found!")
        return []

#  Function to tell a random joke 
def tell_joke(jokes, first_time):
    joke = random.choice(jokes)

    if first_time:
        print("\nAlexa: Munaf wrote this code, and here’s a joke! 😄")
    else:
        print("\nAlexa: Here’s another one! 😂")

    if "?" in joke:
        setup, punchline = joke.split("?", 1)
        print("Alexa:", setup + "?")
        input("Press Enter to hear the punchline...")
        print("Alexa:", punchline)
    else:
        print("Alexa:", joke)

#  Main program loop 
def main():
    jokes = load_jokes("randomJokes.txt")
    if not jokes:
        return

    print("Say 'Alexa tell me a joke' to hear one, or type 'quit' to exit.\n")

    first_time = True

    while True:
        user_input = input("You: ").strip().lower()
        if user_input == "alexa tell me a joke":
            tell_joke(jokes, first_time)
            first_time = False  # after first joke
        elif user_input == "quit":
            print("Alexa: Goodbye! 😄")
            break
        else:
            print("Alexa: I can only tell jokes! Try typing 'Alexa tell me a joke'.")

# Run the program
if __name__ == "__main__":
    main()
