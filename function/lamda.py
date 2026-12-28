# Add 10 to argument a, and return the result:
x = lambda a: a + 10
print(x(5))

# Multiply argument a with argument b and return the result:
# 2 arguments:
x = lambda a, b: a * b
print(x(5, 6))   # 5 * 6 => 30

# 3 arguments:
x = lambda a, b, c : a + b + c
print(x(5 , 3, 2))

x = lambda a, b, c : a + b + c
print(x(5 , 6, 2))

# Why Use Lambda Functions?:

def myfunc(n):
    return lambda a: a * n

mydoubler = myfunc(2)
print(mydoubler(11))

def myfunc(n):
    return lambda a: a * n

mytripler = myfunc(3)
print(mytripler(11))

def myfunc(n):
    return lambda a: a * n

mydoubler = myfunc(2)
mytripler = myfunc(3)

print(mydoubler(11))
print(mytripler(11))

# Lambda with Built-in Functions:
# Using Lambda with map():
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)
# Using Lambda with sorted():
students = [("Emil",25), ("Tobias", 22), ("Linus", 28)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)

words = ["apple", "pie", "banana","cherry"]
sorted_words = sorted(words, key=lambda x: len(x))
print(sorted_words)

#problems : 
#Problem 1: Square of a Number
#Write a lambda function to find the square of a number.
square = lambda x : x * x
print(square(8))
#Problem 2: Add Two Numbers
# Write a lambda function to add two numbers.
add = lambda a, b: a + b
print(add(10, 20))
#Problem 3: Find the Cube
#Write a lambda function to calculate the cube of a number.
cube = lambda x : x ** 3
print(cube(5))
# Problem 4: Check Even or Odd:
#Write a lambda function to check whether a number is even or odd.
check = lambda x: "Even" if x % 2 == 0 else "Odd"
print(check(8))








