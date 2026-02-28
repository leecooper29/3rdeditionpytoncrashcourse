# custom list manipulation, seeing the world
locations = ["london", "dubai", "puerto rico", "mexico", "california"]

print("Original order:", locations)

#4-10 slicing
print(f"The first three items in the list are: {locations[0:2]}")
print(f"Three items from the middle of the list are {locations[1:4]}")
print(f"The last three items in the list are {locations[2:]}")

print("Alphabetical order:", sorted(locations))
print("Still original order:", locations)

print("First item in original order:", locations[0])

print("Reverse alphabetical order:", sorted(locations, reverse=True))
print("Still original order:", locations)

locations.reverse()
print("After reverse():", locations)

locations.reverse()
print("After second reverse():", locations)

locations.sort()
print("After sort():", locations)

locations.sort(reverse=True)
print("After sort(reverse=True):", locations)

print("First list item:", locations[0])