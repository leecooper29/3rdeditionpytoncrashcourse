#prompting a users input
# name = input("Please enter your name:")
# print(f"\nHello, {name}!")

prompt = "If you tell us who you are, we can personalize the messages you see."
prompt += "\nWhat is your first name? "
name = input(prompt)
print(f"\nHello, {name}!")

age = input("Please enter your age:")
# age = int(age)

if age <= 21:
    print("you are not old enough to drink")

print(type(age))

#module operator examples

print(4%3)
print(5%3)
print(7%3)
