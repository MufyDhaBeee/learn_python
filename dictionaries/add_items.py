#adding items:
thisdict = {
    "brand": "ford",
    "model": "mustang",
    "year": 1964,
}
thisdict["color"] = "red"
print(thisdict)

#update items:
thisdict = {
    "brand": "ford",
    "model": "mustang",
    "year": 1964
}
thisdict.update({"color": "red"})
print(thisdict)