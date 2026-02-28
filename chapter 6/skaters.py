skaters = []

for person in range(10):
    new_skater = {
        'race': 'black', 
        'trick': 'harflip',
        "sponsor": 'element'
    }
    skaters.append(new_skater)

#show the rist 5 skaters
for person in skaters[:5]:
    print(person)
print("...")

#show how many skater you have created
print(f"Total number of skaters: {len(skaters)}")