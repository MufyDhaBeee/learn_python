#if....elif......else:
a = 200
b = 33
if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")
else:
    print("a is greater than b") 

#else without elif:

a = 200
b = 33
if b > a:
    print("b is a greater than a")
else:
    print("b is not a greater than a")


number = 7
if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")

number = 8
if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")

#complete if-elif-else Chain:
temperature = 35
if temperature > 30:
    print("It's hot outside!")
elif temperature > 20:
    print("It's warm outside!")
elif temperature > 10:
    print("It's cool outside!")
else:
    print("It's cold outside!")


#Else as fallback:
username = "Emil"
if len(username) > 0 :
    print(f"Welcome, {username}!")
else:
    print("Error: Username cannot be empty")

username = ""
if len(username) > 0:
    print(f"Welcome, {username}!")
else:
    print("Error: Username cannot be empty")






