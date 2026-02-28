#9.1 resturants
class Restaurant:
    def __init__(self, resturant_name, cuisine_type, numbers_served):
        self.resturant_name = resturant_name
        self.cuisin_type = cuisine_type

    def describe_resturant(self):
        return f"the name of the resturant is {self.resturant_name} and they serve {self.cuisin_type}"

    def open_resturant(self):
        return f"the resturant is now open"

    def numbers_served(self):
        return f"there have been {self.numbers_served} customers served"
    
    def set_numbers_served(self, number):
        self.numbers_served = number

    def increment_numbers_served(self):
        numbers_served += numbers_served

# Creating instances
restaurant1 = Restaurant('Sakoi', 'Japanese food', 0)
restaurant2 = Restaurant('Rikos', 'Pizza', 0)

# Testing the methods
print(restaurant1.describe_restaurant())
print(restaurant1.open_restaurant())
print(restaurant1.get_numbers_served())

restaurant1.increment_numbers_served(5)
print(restaurant1.get_numbers_served())

#9.2 three resturants
print(Restaurant.describe_resturant())
print(Restaurant.describe_resturant())


class IceCreamStand(Restaurant):
    def __init__(self, flavors):
        self.flavors = flavors

def display_flabors(flavor):
    return f"Each icecream has a different {flavor}"

cone = IceCreamStand('strawberry')
print(cone)

#9.3 users
class User:
    def login_attempts(self):
        return f"There have been {self.attempts} log ins."

    def reset_login_attempts(self):
        self.attempts = 0

class Administration(User):
    def __init__(self, first_name, last_name, account_type, privilages):
        super().__init__(first_name, last_name, account_type, privilages)
        self.privileges = privilages

    def show_privileges(self):
        print(f"Administrator privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")

user1 = User('lee', 'cooper', 'main')   
user2 = User('lorenzo', 'cooper', 'alt') 
print(user1)
print(user2)


class Privaliges():
    def __init__(self, privilages):
        self.privilages = privilages
        pass

    def my_privilages(self, privilages):
        return f"my privilages are - {privilages}"