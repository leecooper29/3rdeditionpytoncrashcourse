#8.14 make a car
def make_car(manufacture, model, color, **kwargs):
    kwargs['manufacture'] = manufacture
    kwargs['model'] = model
    kwargs['color'] = color
    return kwargs