#4.1 pizzas
pizzas = ["bacon", "pepporoni", "margarita"]
for pizza in pizzas:
    print(pizza)
    print(f"I like {pizza} pizza.")
print("Pizza is great for get togethers after work.")
print("I really love pizza!")

#4.11 - My Pizzas, Your Pizzas
friends_pizza = pizzas[:]
pizzas.append("cheese")
friends_pizza.append("pinapple")
print("\nMy favorite pizzas are:")
for pizza in pizzas:
    print(f"  - {pizza}")
print("\nMy friend's favorite pizzas are:")
for pizza in friends_pizza:
    print(f"  - {pizza}")

# Demonstrate that these are truly separate lists
print("\n--- Proof they are separate lists ---")
print(f"My list has {len(pizzas)} pizzas")
print(f"My friend's list has {len(friends_pizza)} pizzas")

#4.2 animals
animals = ["penquin", "polar bear", "killer wale"]
for animal in animals:
    print(animal)
print(f"A {animals[0]} is a good representation for linux.")
print(f"All of these animals all live in the arctic")
print(f"A {animals[1]} is very violent when provoked")

#4.10 - Slices (added to the animals program)
print("\nThe first three items in the list are:")
print(animals[:3])

print("\nThree items from the middle of the list are:")
print(animals[0:3])

print("\nThe last three items in the list are:")
print(animals[-3:])