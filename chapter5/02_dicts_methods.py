
cars = {
    "Toyota": 2020,
    "Honda": 2018,
    "Ford": 2019,
    "Chevrolet": 2021
}

print(cars.items()) # only give key-value pairs    
print(cars.keys()) # returns  only all keys
print(cars.values()) # returns only all values


cars.update({"Ford" : 2022 , "Tata" : 2023}) # updates the value for the key "Ford"  and adds a new key-value pair for "Tata"
print(cars)   


print(cars.get("Tata")) # returns the value for the key "Tata"
print(cars.get("BMW")) # returns None since "BMW" is not in the dictionary
print(cars("BMW")) # returns Error since "BMW" is not in the dictionary

