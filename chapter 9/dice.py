from random import randint

class Die():
    """Represents a die that can be rolled."""
    def __init__(self, sides=6):
        """Initialize the die with a default of 6 sides."""
        self.sides = sides
    
    def roll_die(self):
        """Roll the die and print the result."""
        result = randint(1, self.sides)
        print(result)
        return result

# Make a 6-sided die and roll it 10 times
print("Rolling a 6-sided die 10 times:")
print("--------------------------")
d6 = Die()
for _ in range(5):
    d6.roll_die()

print("\nRolling a 10-sided die 10 times:")
print("--------------------------")
d10 = Die(10)
for _ in range(5):
    d10.roll_die()

print("\nRolling a 20-sided die 10 times:")
print("--------------------------")
d20 = Die(20)
for _ in range(5):
    d20.roll_die()