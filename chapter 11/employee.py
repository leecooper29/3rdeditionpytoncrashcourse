class Employee():
    def __init__(self, firstname, lastname, salary):
        self.firstname = firstname
        self.lastname = lastname 
        self.salary = salary

    def give_raise(self, amount=5000):
        self.salary += amount
        return f"added {amount} to user's pay."

    def __str__(self):
        return f"{self.firstname} {self.lastname}: ${self.salary}"

user = Employee("Lee", "Cooper", 110000)
print(user)

user.give_raise()
print(user)

user.give_raise(500)
print(user)