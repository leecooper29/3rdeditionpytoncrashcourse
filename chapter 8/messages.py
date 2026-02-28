#8.1 message
def display_messsge():
    print('learning about functions in python.')

display_messsge()

#8.2 favorite book
def favorite_book(title):
    print(f"one of my favorite books is {title}")

favorite_book('the Pyschology of Money.')

#8.3 t-shirt
def make_shirt(size, message):
    print(f"The shirt is {size}: with a message that says {message}.")

make_shirt(size='xl', message='vintage')
make_shirt('m', 'Wutang Clan')
make_shirt('l', 'I love python')

#8.5 cities
def describe_city(name, country='us'):
    """describing a city based on the name and country"""
    print(f"{name} is in {country}")

describe_city('new york')
describe_city('san fransisco')
describe_city('tokyo', 'japan')

#city names 
def city_country(name, country):
    print(f"{name}, {country}")

city_country('san fransiscio', 'united states')
city_country('stamford', 'united states')

#make album
def make_album(artist, title):
    """Build a dictionary describing a music album."""
    album = {'artist': artist, 'title': title}
    return album

album1 = make_album('Pink Floyd', 'The Dark Side of the Moon')
album2 = make_album('The Beatles', 'Abbey Road')

print(album1)
print(album2)

#8.9 messages
messages = ["python is dope", "chris joslin was here", "youtube is dope"]

def show_messages(message_list):
    for message in message_list:
        print(messages)

show_messages(messages)

#8.10 sending messages
def send_messages(messages, sent_messages):
    """Print each message and move it to sent_messages list."""
    while messages:
        current_message = messages.pop(0)
        print(current_message)
        sent_messages.append(current_message)

sent_messages = []

print("Sending messages:\n")
send_messages(messages, sent_messages)

#line space for clarification
print("\n")

#8.13 build your own profile
def build_profile(first, last, **user_info):
    user_info['first'] = first
    user_info['last'] = last
    return user_info

my_profile = build_profile('lee', 'cooper', location="nyc", field="computer science")
print(my_profile)
    
#8.14 make a car
def make_car(manufacture, model, color, **kwargs):
    kwargs['manufacture'] = manufacture
    kwargs['model'] = model
    kwargs['color'] = color
    return kwargs

def add_numbers(num1, num2):
    sum = int(num1) + int(num2)
    return sum

print(add_numbers('13', '24'))
print(add_numbers('110', '100'))

