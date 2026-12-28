#variables:
#x=5
#y="john"
#print(x)
#print(y)  #creating variables

#Variables do not need to be declared with any particular type, and can even change type after they have been set.
"""X= 4
x= "Sally"
print(x)"""

#Casting
"""x=str(3)
y=int(3)
z=float(3)
print(x)
print(y)
print(z)
"""

#type()function:
"""x=5
y="John"
print(type(x))
print(type(y))
"""

#Single quotes & Double quotes:
"""x="John"
y='John'
print(x)
print(y)
"""

#case-sensitive:
"""a=4
A="Sally"
print(a)
print(A)"""

#Naming Variable
"""myvar = "John"
my_var = "John"
_my_var = "John"
myVar ="John"
MYVAR="John"
myvar2= "John"
print(myvar)
print(my_var)
print(_my_var)
print(myVar)
print(MYVAR)
print(myvar2)

#2myvar="John"
my-var = "John"
my var = "John"
#print(2myvar)
print(my-var)
print(my var)"""

"""myVariableName = "John"  #camel case
MyVariableName= "John" #pascal case
my_variable_name = "john" #snake case"""

#Many Values to Multiple Variables
"""x, y, z = "orange", "Banana", "Cherry"
print(x)
print(y)
print(z)
"""
#One Value to Multiple Variables
"""x = y = z = "Orange"
print(x)
print(y)
print(z)"""

#unpack collection:
"""fruits = ["apple", "orange", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)"""

"""x= "Python is awesome"
print(x)"""

"""x = "Python"
y= "is"
z= "Awesome"
print(x,y,z)"""

#output variable:
"""x="Python is awesome"
print(x)"""

"""x= "Python"
y= "is"
z = "awesome"                                                                                                                                                                                                                                                                                                  

x  = "Python"
y = "iS = 
Z = "awesome"
print(x + y + z)"""

"""x = 5
y = 10
print(x + y)"""


"""x = 5
y = "John"
print(x + y)"""  #we got a  error: it is a unsupported operend type

"""x = 5
y = "John"
print(x, y)""" # this is worked we got output : 5 John

"""x = "5"
y = "john"
print(x + y)"""

#Global Variables:

"""x = "awesome"
def myfunc():
    print("Python is " + x)

myfunc()"""


"""x = "awesome"

def myfunc():
    x = "fanastic"
    print("Python is" + x)

myfunc()
print("Python is " + x)"""

"""def myfunc():
    global x
    x = "fantastic"
myfunc()
print("Python is "  + x)"""

x = "awesome"
def myfunc():
    global X
    x = "fantastic"
myfunc()
print("Python is " + x)

