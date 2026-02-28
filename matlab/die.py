from random import randint
import plotly.express as px

class Die:
    """A class representing a single die."""
    def __init__(self, num_sides=6):
        """Initialize the die with a given number of sides."""
        self.num_sides = num_sides

    def roll(self):
        """Simulate rolling the die and return the result."""
        return randint(1, self.num_sides)

#die_results.py  
# make some rolls and tally results in a list
die_1 = Die()
dice_2 = Die(10)

results = []
for roll_num in range(20_000):
    # result = die_1.roll()
    result = die_1.roll() + dice_2.roll()
    results.append(result)      
    print("10 rolls of a 6-sided die:", results)

frequencies = []
max_result = die_1.num_sides + dice_2.num_sides 
poss_results = list(range(1, die_1.num_sides + 1))
for value in poss_results:
    frequency = results.count(value)
    print(f"Value {value} was rolled {frequency} times.")

print(frequency)

#visualizing the result.
# title = "Results of rolling one D6 100 times"
title = "Results of rolling one D6 and one D10 20,000 times"
labels = {'x':'Result', 'y':'Frequency of Result'}
fig = px.bar(x=poss_results, y=[results.count(value) for value in poss_results])
fig.update_layout(xaxis_dtick=1)

fig.write_html('dice_visual_d6d10.html')

fig.show()

