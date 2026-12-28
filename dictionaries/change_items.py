#change values:
thisdict = {
    "brand":"ford",
    "model": "mustang",
    "year": 1964
}
thisdict["year"] = 2018
print(thisdict)
#update dictionary:
thisdict = {
    "brand": "ford",
    "model": "mustang",
    "year":1964,
}
thisdict.update({"year" : 2020})
print(thisdict)