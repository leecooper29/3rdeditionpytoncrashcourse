#7.5 pizza toppings
prompt = "Enter a series of pizza toppings."
prompt += "\n(Enter 'quit' when you are finished.) "

while True:
    topping = input(property)

    if topping == 'quit':
        break

    print(f"I'll add {topping} to your pizza.")

#7.6 movie tickets
print("movie ticket pricing")
print("--------------------")

while True:
    age_input = input("\nEnter the person's age:")

    if age_input == 'quit':
        print("Enjoy the movie")
        break

    age = int(age_input)

    if age < 3:
        price = 0
        print(f"The ticket is free!")
    elif age <= 12:
        price = 10
        print(f"The ticket costs ${price}.")
    else:
        price = 15
        print(f"The ticket costs ${price}.")

#7.7 infinite loop
# This loop runs forever!
# x = 1
# while x <= 5:
#     print(x)