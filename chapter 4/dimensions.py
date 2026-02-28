#tuple are lists that cannot be changed
#tuple are what we call immutable
dimensions = (200, 50)
print(dimensions[0])
print(dimensions[1])

print("Original dimenstions")
for dimension in dimensions:
    print(dimension)

dimensions = (400, 190)
print("\nModified dimensions:")
for dimension in dimensions:
    print(dimension)

rectangle_values = (20, 18, 35, 82)

print("\nThese are the values.")
for value in rectangle_values:
    print(value)

#2500 tuples have relationships with each other, they are called a list of tuples
# example
favorite_languages = [
    ('jen', 'python'),
    ('sarah', 'c'),
    ('edward', 'ruby'),
    ('phil', 'python'),
]
for name, language in favorite_languages:
    print(f"===================================")
    print(f"{name.title()}'s favorite language is {language.title()}.")
    print(f"===================================")