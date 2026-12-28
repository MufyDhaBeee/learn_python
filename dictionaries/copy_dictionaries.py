thisdict = {
    "brand": "ford",
    "model": "mustang",
    "year" : 1964,
}
mydict = thisdict.copy()
print(mydict)

thisdict = {
    "brand" : "ford",
    "model": "mustang",
    "year": 1964,
}
mydict = dict(thisdict)
print(mydict)