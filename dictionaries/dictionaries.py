thisdict = {
    "brand" : "Ford",
    "model" : "mustang",
    "year" : 1964

}
print(thisdict)
#key values:
thisdict = {
    "brand" : "Ford",
    "model" : "mustang",
    "year" : 1964,
}
print(thisdict["brand"])
#duplicates not allowed:
thisdict = {
    "brand" : "Ford",
    "model" : "mustang",
    "year"  : "1964",
    "year"  : "2020",
}
print(thisdict)

#dictionaries length:
print(len(thisdict))
#data types:
thisdict = {
    "brand": "ford",
    "electric": False,
    "year": "1964",
    "colors": ["red", "black","white"],
}
print(thisdict)

#type():
thisdict = {
    "brand" : "ford",
    "model": "mustang",
    "year": 1964,

}
print(type(thisdict))

#dict constructor:
thisdict = dict(name = "John", age = 36, country = "Norway")
print(thisdict)