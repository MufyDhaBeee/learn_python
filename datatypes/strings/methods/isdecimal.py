txt = "1234"
x = txt.isdecimal()
print(x)

a = "\u0030"
b = "\u0047"
print(a.isdecimal())
print(b.isdecimal())

#isdigit:
txt = "50800"
x = txt.isdigit()
print(x)

a = "\u0030" #unicode for 0
b = "\u00B2" #unicode for ²
print(a.isdigit())
print(b.isdigit())

#isidentifier
txt = "Demo"
x = txt.isidentifier()
print(x)

a = "My Folder"
b = "Demo002"
c = "2bring"
d = "my demo"
print(a.isidentifier())
print(b.isidentifier())
print(c.isidentifier())
print(d.isidentifier())

#islower():
txt = "hello world!"
x = txt.islower()
print(x)

a = "Hello world"
b = "hello 123"
c = "mynameisPeter"
print(a.islower())
print(b.islower())
print(c.islower())

#isnumeric:
txt = "565543"
x = txt.isnumeric()
print(x)

a = "\u0030" #unicode for 0
b = "\u00B2" #unicode for &sup2;
c = "10km2"
d = "-1"
e = "1.5"
print(a.isnumeric())
print(b.isnumeric())
print(c.isnumeric())
print(d.isnumeric())
print(e.isnumeric())

#isprintable:
txt = "Hello, Are you #1?"
x = txt.isprintable()
print(x)

txt = "Hello!\nAre you #1"
x = txt.isprintable()
print(x)
