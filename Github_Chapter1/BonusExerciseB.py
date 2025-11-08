# Exercise B: Locations List

locations = ['dubai', 'paris', 'switzerland', 'London', 'amsterdam', 'New York']

print("Original list:", locations)
print("Length of list:", len(locations))

print("\nSorted (alphabetical):", sorted(locations))
print("Still original:", locations)

print("\nSorted (reverse alphabetical):", sorted(locations, reverse=True))
print("Still original:", locations)

locations.reverse()
print("\nAfter reverse():", locations)

locations.sort()
print("\nAfter sort() alphabetical:", locations)

locations.sort(reverse=True)
print("\nAfter sort() reverse alphabetical:", locations)
