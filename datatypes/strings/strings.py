#python strings
"""print("Hello")
print('Hello')"""
#Quote inside quote:
"""print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')"""
#Assign String to a Variable:
"""a = "Hello"
print(a)"""
#Multiline Strings:
'''a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)'''
"""a = '''Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.'''
print(a)"""
#Strings are Arrays:
"""a = "Hello World!"
print(a[0])
print(a[1])
print(a[2])
print(a[3])
print(a[4])"""
#Looping Through a String:
'''for x in "banana":
    print(x)
    #String Length:
    a = "Hello, World!"
    print(len(a))'''
#String Length:
"""a = "Hello, World!"
print(len(a))"""
#check String
"""txt = "The best things in life are free!"
print("free" in txt)"""

"""txt = "The best things in life are free!"
print("free" in txt)"""

"""if "free" in txt:
    print("Yes, 'free' is present.")"""
#check is Not
txt = "The best things in life are free!"
print("expensive" in txt)
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")
