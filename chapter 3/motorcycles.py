motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)

motorcycles[0] = "ninja"
print(motorcycles)

#adding an item to a list
motorcycles.append('bmw')
print(motorcycles)

#adding an item to a list at a specific index
motorcycles.insert(4, 'benz')

del motorcycles[2]
print(motorcycles)

removed_motorcyle = motorcycles.pop(0)
print(motorcycles)
print(f"The last motorcycle that I owned was a {removed_motorcyle.title()}")

too_exmpensive = 'bmw'
motorcycles.remove(too_exmpensive)
print(f"\n{too_exmpensive.title()} is too expensive for me.")

teslas = ['model s', 'model 3', 'model x', 'model y']
print(teslas)

teslas[0] = 'model z'
print(teslas)

teslas.append('model 2')
print(teslas)

teslas.insert(2, 'model 1')
print(teslas)