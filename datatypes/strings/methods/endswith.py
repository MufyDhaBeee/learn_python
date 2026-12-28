txt = "Hello, welcome to my world."
x = txt.endswith(".")
print(x)

txt = "Hello, welcome to my world"
x = txt.endswith("f")
print(x)

txt = "Hello, welcome to my world."
x = txt.endswith("my world.")
print(x)

txt = "Hello, welcome to my world."
x = txt.endswith("my world", 5, 11)
print(x)

txt = "Hello, welcome to my world."
x = txt.endswith(("my world.", "castle")) 
print(x)

#expandstab():
txt = "H\te\tl\tl\to"
x =  txt.expandtabs(2)
print(x)

txt = "H\te\tl\tl\to"
print(txt)
print(txt.expandtabs())
print(txt.expandtabs(2))
print(txt.expandtabs(4))
print(txt.expandtabs(10))

#find():
txt = "Hello, welcome to my world"
x = txt.find("welcome")
print(x)

txt = "Hello, welcome to my world"
x = txt.find("d")
print(x)

txt = "Hello, welcome to my world"
x = txt.find("e", 5, 10)
print(x)

txt = "Hello, welcome to my world"
print(txt.find("q"))
print(txt.index("q"))



