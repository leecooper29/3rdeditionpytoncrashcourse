# 6.7 Create three dictionaries representing different people
person_1 = {
    'first_name': 'Sarah',
    'last_name': 'Johnson',
    'age': 28,
    'city': 'Portland'
}
person_2 = {
    'first_name': 'Michael',
    'last_name': 'Chen',
    'age': 35,
    'city': 'Seattle'
}
person_3 = {
    'first_name': 'Emma',
    'last_name': 'Rodriguez',
    'age': 42,
    'city': 'Austin'
}

# Store all three dictionaries in a list
people = [person_1, person_2, person_3]

# Loop through the list and print everything about each person
for person in people:
    print(f"\nPerson Information:")
    print(f"  First Name: {person['first_name']}")
    print(f"  Last Name: {person['last_name']}")
    print(f"  Age: {person['age']}")
    print(f"  City: {person['city']}")

#6.11 Cities
cities = {
    'Tokyo': {
        'country': 'Japan',
        'population': 37_400_000,
        'fact': 'Tokyo is the world\'s largest metropolitan area by population'
    },
    'Cairo': {
        'country': 'Egypt',
        'population': 21_300_000,
        'fact': 'Cairo is home to the Great Pyramid of Giza, one of the Seven Wonders of the Ancient World'
    },
    'Rio de Janeiro': {
        'country': 'Brazil',
        'population': 13_700_000,
        'fact': 'Rio de Janeiro is famous for its annual Carnival festival and iconic Christ the Redeemer statue'
    }
}

# Print information about each city
for city, info in cities.items():
    print(f"\n{city}:")
    print(f"  Country: {info['country']}")
    print(f"  Population: {info['population']:,}")
    print(f"  Fact: {info['fact']}")
