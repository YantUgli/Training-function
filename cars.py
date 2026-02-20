def make_car(manufaktur, model, **carsInfo):
    carsInfo['manufaktur'] = manufaktur
    carsInfo['model'] = model
    return carsInfo

car = make_car('subaru', 'outback', color = 'blue', tow_pacakge = True)

print(car)
print(type(car))
