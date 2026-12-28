txt = "For only {price:.2f} dollars!"
print(txt.format(price = 49))

age = 36
txt = "My name is John, I am {}"
print(txt.format(age))

quantity = 3
itemno = 565
price = 49.95
myorder = "I want {} pieces of item {} for {} dollars."
print(myorder.format(quantity, itemno, price))

#placeholders:
txt1 = "My name is {fname} , I'm {age}".format(fname = "John", age  = 36)
print(txt1)
txt2 = "My name is {0}, I'm {1}".format("John", 36)
print(txt2)
txt3 = "My name is {}, I'm {}". format("John", 36)
print(txt3)

#formatting types:
txt = "We have {:<8} chickens."   #left align
print(txt.format(49))
txt = "We have {:>8} chickens."   #right align
print(txt.format(49))
txt = "We have {:^8} chickens."    #center
print(txt.format(49))
txt = "The temperature is {:=8} degrees celsius." #Places the sign to the left most position
print(txt.format(-5))
txt = "The temperature is {:+} and {:+} degrees celsius."
print(txt.format(-3, 7))
txt = "The temperature is {:-} and {:-} degrees celsius."
print(txt.format(-3,7))
txt = "The temperature is {: } and {: } degrees celsius."
print(txt.format(-3,7))
txt ="The temperature is {:,} years old."
print(txt.format(13800000000))
txt ="The temperature is {:_} years old." #Use a underscore as a thousand separator
print(txt.format(13800000000))
txt = "The binary version of {0} is {0: b}"
print(txt.format(5))
txt = "We have {:d} chickens."
print(txt.format(0b101))
txt = "We have {:e} chickens."
print(txt.format(5))
txt = "We have {:E} chickens."
print(txt.format(5))
txt = "The price is {:.2f} dollars"
print(txt.format(45))
txt = "The price is {:f} dollars"
print(txt.format(45))
txt = "The octal version of {0} is {0: o}"  #octal format
print(txt.format(10)) 
txt = "The Hexadecimal version of {0} is {0:x}"
print(txt.format(255))
txt = "The Hexadecimal version of {0} is {0:X}"
print(txt.format(255))
txt = "You scored {:%}"
print(txt.format(0.25))
txt = "You scored {:.0%}"
print(txt.format(0.25))

#format map

myvar = {"name" : "Jane", "age" : 36}
txt = "Happy Birthday {name} you are now on level {age}"
print(txt.format_map(myvar))
