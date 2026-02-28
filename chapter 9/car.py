"""a set of classes used to represent gas and alectric cars"""
class Car:
    """A simple attempt to represent a car."""
    
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0
    
    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make.title()} {self.model.title()}"
        return long_name

    def read_odometer(self):
        print(f"This car has {self.odometer_reading} miles on it")

    def get_range(self):
        """Print a statement about the range this battery provides."""
        if self.battery_size == 75:
            range = 260
        elif self.battery_size == 100:
            srange = 315
        print(f"This car can go about {range} miles on a full charge.")
    
    def update_odometer(self, milage):
        if milage >= self.read_odometer:
            self.odometer_reading= milage
        else: 
            print("you cant roll back and odometer")


class Battery:
    """A simple attempt to model a battery for an electric car."""
    
    def __init__(self, battery_size=75):
        """Initialize the battery's attributes."""
        self.battery_size = battery_size
    
    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.battery_size}-kWh battery.")


class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""
    
    def __init__(self, make, model, year, battery_size=75):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an electric car.
        """
        self.battery_size = battery_size

        super().__init__(make, model, year)
        self.battery = Battery()

    def get_range(self):
        """Print a statement about the range this battery provides."""
        if self.battery_size == 75:
            range = 260
        elif self.battery_size == 100:
            srange = 315
        print(f"This car can go about {range} miles on a full charge.") 

    def upgrade_battery(self):
        if self.battery_size != 100:
            self.battery_size = 100
            print("Upgraded the battery to 100 kWh.")
        else:
            print("The battery is already upgraded.")


new_car = ElectricCar('tesla', 'model s', 2019)
print("\n New electric car:")
print("----------------------")

new_car.battery.describe_battery()
new_car.get_descriptive_name()
new_car.upgrade_battery()

print(new_car.battery_size)