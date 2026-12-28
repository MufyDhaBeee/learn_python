# A function with one argument:
def my_function(fname):
    print(fname + " Refsnes")

my_function("Emil")
my_function("Tobias")
my_function("Linus")

#Parameters vs Arguments:
def my_function(name):
    print("Hello", name)

my_function("Emil")

#Number of Arguments:
def my_function(fname, lname):
    print(fname + " " + lname)
my_function("Emil", "Refsnes")

def my_function(fname, lname):
    print(fname + " " + lname)

my_function("Emil", "formosa")

#Default Parameter Values:
def my_function(name = "friend"):
    print("Hello",name)

my_function("Emil")
my_function("Tobias")
my_function()
my_function("Linus")

# Default value for country parameter:
def my_function(country = "Norway"):
 print("I am from", country)

my_function("Sweden")
my_function("India")
my_function()
my_function("Brazil")

# keyword arguments:
def my_function(name, animal):
    print("i have a", animal)
    print("My", animal + " 's name is", name)

my_function(name = "Buddy", animal = "dog")
#positive arguments:
my_function("dog", "Buddy")
my_function("Buddy", "dog")

# Mixing Positional and Keyword Arguments:
def my_function(animal, name, age):
    print("I have a", age, "year old", animal, "named", name)

my_function("dog", name = "Buddy", age = 5)

#Passing Different Data Types:
def my_function(fruits):
    for fruit in fruits:
        print(fruit)

my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)

def show_person(person):
    print("Name: ", person["name"])
    print("Age: ", person["age"])

my_person = {"name" : "Emil", "age" : 25}
show_person(my_person)

def add_number(x, y):
    return x + y

result = add_number(5 , 3)
print(result)

def get_fruits():
    return ["apple", "banana", "cherry"]


fruits = get_fruits()
print(fruits[0], fruits[1], fruits[2])

def  get_coords():
    return ( 10, 20)

x, y = get_coords()
print("x:", x)
print("y:", y)

# Positional Arguments:
def greet_pos(name, /):
    print("Hello", name)

    greet_pos("Emil")
   # greet_pos(name = "Emil")

def my_function(name):
  print("Hello", name)

my_function(name = "Emil")

# Keyword-Only Arguments:
def greet_kw(*, name):
    print("Hello", name)

greet_kw(name ="Emily")
#greet_kw("Emil")


def combine_args(a, b, /, *, c, d):
    return a + b + c + d

result = combine_args(5 , 10, c = 15, d = 20)
print(result)





