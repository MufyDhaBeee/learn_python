txt = "Hello, Welcome to my world"
x = txt.index("Welcome")
print(x)

txt = "Hello, welcome to my world"
x = txt.index("e")
print(x)

txt = "Hello, welcome to my world"
x = txt.index("e", 5, 10)
print(x)

"""x = "hello, welcome to my world"
x = txt.find("q")
x = txt.index("q")"""

#isalnum
txt = "Company"
x = txt.isalnum()
print(x)

txt = "Company 12"
x = txt.isalnum()
print(x)

#isalpha

txt = "CompanyX"
x = txt.isalpha()
print(x)

txt = "Company10"
x = txt.isalpha()
print(x)

#isascii

txt = "Company123"
x = txt.isascii()
print(x)