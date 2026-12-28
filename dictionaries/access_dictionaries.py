# store with square bracket - []
thisdict = {
    "brand": "ford",
    "model" : "mustang",
    "year" : 1964,
}
x = thisdict["model"]
print(x)
#get method:
x= thisdict.get("model")
print(x)
x = thisdict.get("color")
print(x)

#get keys:
x = thisdict.keys()
print(x)

car = {
    "brand": "Ford",
    "model":"Mustang",
    "year":1964,
}
x = car.keys()
print(x)
car["colors"]="white"
print(x)

#get values:
x = thisdict.values()
print(x)

car = {
    "brand": "Ford",
    "model": "Mustang",
    "year" : 1964,
}
x = car.values()
print(x)
car["year"] = 2020
print(x)

car = {
    "brand": "ford",
    "model":"mustang",
    "year": 1964,
}
x = car.values()
print(x)
car["colors"] = "red"
print(x)

#items:
x = thisdict.items()
print(x)

car = {
    "brand" : "ford",
    "model": "mustang",
    "year":1964,
}
x = car.items()
print(x)
car["year"] = 2020
print(x)

car = {
    "brand":"ford",
    "model":"mustang",
    "year":1964,
}
x = car.items()
print(x)
car["color"] = "red"
print(x)

#check if key Exist:
thisdict = {
    "brand": "ford",
    "model":"mustang",
    "year":1964,
}
if "model" in thisdict:
    print("Yes, 'model' is one of the keys in the thisdict dictionary")
    