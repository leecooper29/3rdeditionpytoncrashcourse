# person custom dictionary in python
#6.1 person
person = {
    "firstname": "lee",
    "lastname": "cooper",
    "age": "25",
    "city": "new york"
}

print(person)
first_name = person['firstname']
print(first_name)

last_name = person['lastname']
print(last_name)

age = person['age']
print(age)

city = person['city']
print(city)

#6.2 favorite numbers
favorite_numbers = {
    'Sarah': 7,
    'Marcus': 42,
    'Elena': 3,
    'Jordan': 18,
    'Aisha': 11
}

print("Favorite numbers:\n")
for name, number in favorite_numbers.items():
    print(f"{name}'s favorite number is {number}.")

# Optional: Add a new person's favorite number
print("\n--- Adding a new entry ---")
favorite_numbers['Daniel'] = 25
print(f"Daniel's favorite number is {favorite_numbers['Daniel']}.")

#6.4 glossary
glossary = {
    "variable": "A container that stores data values in memory",
    "string": "A sequence of characters enclosed in quotes",
    "list": "An ordered collection of items that can be modified",
    "loop": "A programming structure that repeats a block of code",
    "function": "A reusable block of code that performs a specific task"
}

# Print the glossary with neat formatting
print("=== Programming Glossary (dictionary) ===\n")

#looping through a
for key, value in glossary.items():
    print(f"{key.capitalize()}: {value}")

#6.5 rivers create a dictionary of rivers and their countries
rivers = {
    'nile': 'egypt',
    'amazon': 'brazil',
    'yangtze': 'china'
}

# Print a sentence about each river
print("Rivers and their countries:")
for river, country in rivers.items():
    print(f"The {river.title()} runs through {country.title()}.")

print("\nRivers:")
# Print the name of each river
for river in rivers.keys():
    print(river.title())

print("\nCountries:")
# Print the name of each country
for country in rivers.values():
    print(country.title())
