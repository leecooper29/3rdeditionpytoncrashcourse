# manipulations and methods of pythons lists
#3.1 names
names_list = ['george', 'lisa', 'alicia', 'jack', 'kevin']

print(names_list[0].title())
print(names_list[1].title())
print(names_list[2].title())

#3.2 greetings
message = f"{names_list[0].title()} went to the university of maine."
print(message)

#3.3 you own list
transportation_methods = ['car', 'bike', 'motorcyclye', 'train']

message1 = f"Lee takes the {transportation_methods[-1]} to school everyday."
print(message1)

message2 = f"I would like to save to have enough to buy a {transportation_methods[0]}."
print(message2)