#working with dictionaries
# each dictionary has key value pairs
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)

print(alien_0['color'])
print(alien_0['points'])

alien_0['x_position'] = 0
alien_0['y_position'] = 25
print(alien_0)

del alien_0['points']
print(alien_0)

name_value = alien_0.get('name', 'no name assigned')
print(name_value)

#new alien dictionary with new values
alien_1 = {'color': 'blue', 'points': 10}

print(alien_1['color'])
print(alien_1['points'])

alien_1['x_position'] = 0
alien_1['y_position'] = 22
print(alien_1)