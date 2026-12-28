txt = "  "
x = txt.isspace()
print(x)

txt = "    s     "
x = txt.isspace()
print(x)

#istitle:
txt = "Hello,  and welcome to my world"
x = txt.istitle()
print(x)

a = "HELLO, AND WELCOME TO MY WORLD"
b = "Hello"
c = "22 Names"
d = "This Is %'!?"
print(a.istitle())
print(b.istitle())
print(c.istitle())
print(d.istitle())

#isupper:
txt = "This is Now!"
x = txt.isupper()
print(x)

a = "Hello World!"
b = "hello 123"
c = "MY NAME IS PETER"
print(a.isupper())
print(b.isupper())
print(c.isupper())
