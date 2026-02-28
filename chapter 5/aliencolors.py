#alien color one
alien_color = "green"

if alien_color == "green":
    print("player just earned 5 points")
#passes and outputs

if alien_color == "yellow":
    print("no output")
#does not output anything

#5.4-5.5 alien colors two and three
second_color = "blue"

if second_color == "green":
    print("player earned 5 points for shooting an alien")
elif second_color != "green":
    print("player just earned 10 points")
elif second_color == "yellow": 
    print("the player earned 10 points")
elif second_color == "red":
    print("the player earned 15 points")

#write three different versions of this statement
if second_color == "green":
    print("player earned 5 points for shooting an alien")
elif second_color != "yellow":
    print("player just earned 10 points")
elif second_color == "red": 
    print("the player earned 10 points")
elif second_color == "blue":
    print("the player earned 15 points")


#5.6 stages of life
current_age = 22

if current_age < 2:
    print("the person is a baby")
elif current_age < 2 and current_age < 4:
    print("the person is a toddler")
elif current_age <= 13 and current_age < 20:
    print("the person is a teenager")
elif current_age >= 20 and current_age < 65:
    print("the person is an an adult")
else: 
    print("the person is old enough to make their own decisions.")

#favorite fruit
# Create a list of favorite fruits
favorite_fruits = ['mango', 'strawberry', 'pineapple']

# Check for different fruits using independent if statements
if 'mango' in favorite_fruits:
    print("You really like mangoes!")

if 'banana' in favorite_fruits:
    print("You really like bananas!")

if 'strawberry' in favorite_fruits:
    print("You really like strawberries!")

if 'apple' in favorite_fruits:
    print("You really like apples!")

if 'pineapple' in favorite_fruits:
    print("You really like pineapples!")