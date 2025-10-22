
keys = ['cle_1', 'cle_2', 'cle_3']
car = {"brand": "Ford", "model": "Mustang", "year": 1964}

if(0):  # First way 
    my_dict = {}
    for k in keys:
        my_dict[k] = car

if(0):  # Second way
    my_dict = {k: car for k in keys}

if(0):  # The long way
    values = [{"brand": "Ford", "model": "Mustang", "year": 1964} for _ in keys]
    my_dict = dict(zip(keys, values))

if(1):  # The true way!
    my_dict = {k: car.copy() for k in keys}



my_dict['cle_1']['year'] = 2000

print(my_dict)
