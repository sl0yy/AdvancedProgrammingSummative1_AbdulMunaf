# Exercise 11: Year Tuples

year = (2017, 2003, 2011, 2005, 1987, 2009, 2020, 2018, 2009)

print("Value at index -3:", year[-3])

reversed_year = tuple(reversed(year))
print("\nOriginal tuple:", year)
print("Reversed tuple:", reversed_year)

print("\nNumber of times 2009 appears:", year.count(2009))
print("Index of 2018:", year.index(2018))
print("Length of tuple:", len(year))
