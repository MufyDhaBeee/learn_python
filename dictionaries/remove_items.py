# pop():
thisdict = {
    "brand" : "ford",
    "model"  :"mustang",
    "year": 1964,
}
thisdict.pop("model")
print(thisdict)
#popitem():
thisdict = {
    "brand": "ford",
    "model":"mustang",
    "year": 1964,
}
thisdict.popitem()
print(thisdict)
#del:
thisdict = {
    "brand": "ford",
    "model": "mustang",
    "year": 1964,
}
del thisdict["model"]
print(thisdict)

thisdict = {
    "brand" : "ford",
    "model" : "mustang",
    "year" : 1964,
}
#del thisdict
#print(thisdict)

#clear():
thisdict = {
    "brand": "ford",
    "model" : "mustang",
    "year": 1964,

}
thisdict.clear()
print(thisdict)