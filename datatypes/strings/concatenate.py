#concatenate string:
a = "Hello"
b = "world!"
c = a  + b
print(c)
a = "hello"
b = "world!"
c = a + " " + b
print(c)
#python - format strings:
age = 36
txt = f"My name is John, I am {age}" 
print(txt)
age = 18
txt = f"My name is Mufeeda, I am {age}"
print(txt)
#Placeholders and Modifiers:
price = 59
txt = f"The price is {price} dollars"
print(txt)
price = 59
txt = f"The price is {price :.2f} dollars"
print(txt)
txt = f"The price is {20 * 59} dollars"
print(txt)
#Escape Characters:
print("We are the so-called \"Vikings\" from the north")