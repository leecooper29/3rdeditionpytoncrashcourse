# prompting the user to input data
#7.1 rental car
rental = input("What kind of rental car would you like? ")
rental = str(rental)

print(f"let me see if I can find you a {rental}")

#7.2 resturant seating
setting = input("How many people are in you dinner group ")
setting = int(setting)

if setting > 8:
    print("you wll have to wait for a table")
else: 
    print("the table is ready")

#7.3 multiples of ten
number = input("Please enter a number: ")

if number % 10 == 0:
    print(f"{number} is a multiple of 10")
else: 
    print(f"{number} is not multiple of 10")
