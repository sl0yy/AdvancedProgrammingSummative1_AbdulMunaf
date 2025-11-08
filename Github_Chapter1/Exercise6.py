# Exercise 6: FizzBuzz

# alright so basically we loop from 1 to 100 cuz the question says so
for i in range(1, 101):
    # if the number is divisible by both 3 and 5, just print FizzBuzz and be done
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    # if it's only divisible by 3, print Fizz
    elif i % 3 == 0:
        print("Fizz")
    # if it's only divisible by 5, print Buzz
    elif i % 5 == 0:
        print("Buzz")
    # otherwise... just print the number normally, nothing special here
    else:
        print(i)
