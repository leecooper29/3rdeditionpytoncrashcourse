# numbers, list, manipulations
for value in range(1, 6):
    print(value)

million = list(range(1, 1000001))
print(million)

nums = list(range(1, 11))
print(nums) 

#even numbers
even_numbers = list(range(2, 11, 2))
print(even_numbers)

#squares of numbers
squares = []
for value in range(1, 11):
    squares.append(value**2)
print(squares)

#4.3 counting to twenty
for value in range(1, 21):
    print(value)

#4.4 one million
large_list = []
for value in range(1, 1000001):
    print(value)

#4.6 odd numbers
odd_numbers = list(range(1, 21, 2))
print(odd_numbers)

#4.7 threes
threes = list(range(3, 31, 3))
print(threes)

#4.8 cubes
cubes = [number ** 3 for number in range(1, 11)]

for cube in cubes:
    print(cube)
print(cubes)