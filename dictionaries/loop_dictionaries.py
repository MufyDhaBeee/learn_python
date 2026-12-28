thisdict = {
    "brand" : "ford",
    "model": "mustang",
    "year": 1964
}
for x in thisdict:
    print(x)

thisdict = {
    "brand": "ford",
    "model": "mustang",
    "year" : 1964,
}
for x in thisdict.keys():
   print(x)

thisdict = {
    "brand": "ford",
    "model": "mustang",
    "year": 1964
}
for x in thisdict:
    print(thisdict[x])

thisdict = {
    "brand" : "ford",
    "model": "mustang",
    "year": 1964,
}
for x in thisdict.values():
    print(x)

thisdict = {
    "brand": "ford",
    "model": "mustang",
    "year": 1964,
}
for x, y in thisdict.items():
    print(x, y)