myTuple = ("John", "peter", "Vicky")
x = "#".join(myTuple)
print(x)

myDict = { "name" : "John", "country" : "Norway"}
mySeparator = "TEST"
x = mySeparator.join(myDict)
print(x)

#ljust:
txt = "banana"
x = txt.ljust(20)
print(x, "is my favourite fruit.")

txt = "banana"
x = txt.ljust(20,"o")
print(x)

#lower:
txt = "Hello my FRIENDS"
x = txt.lower()
print(x)

#lstrip:
txt = "     banana     "
x = txt.lstrip()
print("of all fruits", x, "is my favorite")

txt = ",,,,,ssaaww.....banana"
x = txt.lstrip(",.asw")
print(x)
