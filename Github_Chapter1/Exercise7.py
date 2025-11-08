# Exercise 7: Even Numbers

# looping from 1 all the way to 100 cuz... yeah, that’s what they said
for i in range(1, 101):
    # if the number isn’t even, just skip it, we don’t care
    if i % 2 != 0:
        continue
    # if we made it here, it means it’s even, so print it
    print(i)
