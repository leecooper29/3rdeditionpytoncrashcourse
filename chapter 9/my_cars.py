from car import *
import car

my_beetle = Car('volkswagen', 'beetle', 2019)
print(my_beetle.get_descriptive_name())

new_Car = car.Car('nissan', 'skuline', 2025)
print(new_Car.get_descriptive_name())
new_Car.odometer_reading = 22
new_Car.read_odometer()

my_new_car = Car('audi', 'a4', 2019)
print(my_new_car.get_descriptive_name())
my_new_car.odometer_reading = 23
my_new_car.read_odometer()

# Create an electric car and test it
my_tesla = ElectricCar('tesla', 'model s', 2019)
print(my_tesla.get_descriptive_name())
my_tesla.battery.describe_battery()

my_tesla_roadster = car.ElectricCar('tesla', 'roadster', 2019)
print(my_tesla_roadster.get_descriptive_name())