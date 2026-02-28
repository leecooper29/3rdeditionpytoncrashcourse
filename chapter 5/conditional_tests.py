# String equality and inequality tests
car = 'bmw'
print("=== String Equality Tests ===")
print("Is car == 'bmw'? I predict True.")
print(car == 'bmw')

print("\nIs car == 'audi'? I predict False.")
print(car == 'audi')

print("\nIs car != 'audi'? I predict True.")
print(car != 'audi')

# Tests using lower() method
print("\n=== Tests with lower() Method ===")
car_brand = 'BMW'
print("Is car_brand.lower() == 'bmw'? I predict True.")
print(car_brand.lower() == 'bmw')

print("\nIs car_brand.lower() == 'audi'? I predict False.")
print(car_brand.lower() == 'audi')

# Numerical tests
print("\n=== Numerical Tests ===")
age = 25
print("Is age == 25? I predict True.")
print(age == 25)

print("\nIs age != 30? I predict True.")
print(age != 30)

print("\nIs age > 20? I predict True.")
print(age > 20)

print("\nIs age < 30? I predict True.")
print(age < 30)

print("\nIs age >= 25? I predict True.")
print(age >= 25)

print("\nIs age <= 25? I predict True.")
print(age <= 25)

# Tests using 'and' keyword
print("\n=== Tests with 'and' Keyword ===")
age = 22
print("Is age >= 18 and age <= 65? I predict True.")
print(age >= 18 and age <= 65)

print("\nIs age >= 25 and age <= 30? I predict False.")
print(age >= 25 and age <= 30)

# Tests using 'or' keyword
print("\n=== Tests with 'or' Keyword ===")
car = 'honda'
print("Is car == 'bmw' or car == 'honda'? I predict True.")
print(car == 'bmw' or car == 'honda')

print("\nIs car == 'bmw' or car == 'audi'? I predict False.")
print(car == 'bmw' or car == 'audi')

print("\n=== Test if Item is in List ===")
books = ["psychology of money", "intelligent investor", "harry potter"]
print("Is 'harry potter' in books? I predict True.")
print('harry potter' in books)

print("\nIs 'rich dad poor dad' in books? I predict False.")
print('rich dad poor dad' in books)

print("\n=== Test if Item is NOT in List ===")
print("Is 'atomic habits' not in books? I predict True.")
print('atomic habits' not in books)

print("\nIs 'harry potter' not in books? I predict False.")
print('harry potter' not in books)

# Bonus: Combining multiple conditions
age = 30
has_license = True
print("Is age >= 18 and has_license == True? I predict True.")
print(age >= 18 and has_license == True)

favorite_book = "intelligent investor"
print("\nIs favorite_book in books and age > 25? I predict True.")
print(favorite_book in books and age > 25)