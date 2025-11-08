# Exercise 9: Integer List

nums = [12, 5, 8, 20, 3, 15, 9, 2, 17, 6]

# print the list one by one (yeah, just looping through it)
for n in nums:
    print(n)

print("\nHighest value:", max(nums))
print("Lowest value:", min(nums))

nums.sort()
print("\nAscending order:", nums)

nums.sort(reverse=True)
print("Descending order:", nums)

# adding two more numbers just cuz we have to
nums.append(25)
nums.append(1)

print("\nList after appending:", nums)
