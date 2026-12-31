import mymodule

mymodule.greeting("Jonathan")

a = mymodule.person1["age"]
print(a)


import mymodule as mx

a = mx.person1["age"]
print(a)

import platform

print(platform.system())

names = dir(platform)
print(names[:5])


from mymodule import person1

print(person1["age"])

