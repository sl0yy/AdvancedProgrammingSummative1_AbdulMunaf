# Exercise 13: Product of list items

def product_of_list(nums):
    product = 1
    for n in nums:
        product *= n
    return product

numbers = [2, 4, 6, 3]
result = product_of_list(numbers)

print("The product of the list items is:", result)
