#clear():
car= {
    "brand": "ford",
    "model": "mustang",
    "year": 1964,
}
car.clear()
print(car)

#copy():
car = {
    "brand": "ford",
    "model": "mustang",
    "year": 1964,
}
car.copy()
print(car)
#fromkeys:
x = ('key1', 'key2', 'key3')
y = 0
thisdict = dict.fromkeys(x , y)
print(thisdict)

x = ('key1', 'key2','key3')
thisdict = dict.fromkeys(x)
print(thisdict)

#get():
car = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = car.get("model")
print(x)

car = {
    "brand": "ford",
    "model" : "Mustang",
    "year": 1964,

}

x = car.get("price",15000)
print(x)

#items:
car = {
    "brand": "ford",
    "model": "mustang",
    "year": 1964,
}
x = car.items()
print(x)

car = {
    "brand" : "ford",
    "model" : "mustang",
    "year"  : 1964
}
x =  car.items()
car["year"] = 2018
print(x)

#keys():
car = {
    "brand" : "ford",
    "model" : "mustang",
    "year": 1964,
}
x = car.keys()
print(x)

car = {
    "brand" : "ford",
    "model" : "mustang",
    "year": 1964,
}
x = car.keys()
car["color"] = "white"
print(x)

#pop():
car = {
    "brand" : "ford",
    "model" : "mustang",
    "year": 1964,
}
car.pop("model")
print(car)

car = {
    "brand" : "ford",
    "model" : "mustang",
    "year": 1964,
}
x = car.pop("model")
print(x)

#popitem():
car = {
    "brand" : "ford",
    "model" : "mustang",
    "year": 1964,
}
car.popitem()
print(car)

car = {
    "brand" : "ford",
    "model" : "mustang",
    "year": 1964,
}
x = car.popitem()
print(x)
#setdefault:
car = {
    "brand" : "ford",
    "model" : "mustang",
    "year": 1964,
}
x = car.setdefault("model", "Bronco")
print(x)

car = {
    "brand" : "ford",
    "model" : "mustang",
    "year": 1964,
}
x = car.setdefault("color", "white")
print(x)
#update:
car = {
    "brand": "ford",
    "model":"mustang",
    "year": 1964,
}
car.update({"color" : "white"})
print(car)
#values():
car = {
     "brand": "ford",
    "model":"mustang",
    "year": 1964,

}
x = car.values()
print(x)