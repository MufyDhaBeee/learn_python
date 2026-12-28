# Arbitrary Arguments - *args:
def my_function(*kids):
    print("The youngest child is " + kids[2])

my_function("Emil", "Tobias", "Linus")

# What is *args?
def my_function(*args):
    print("Type:", type(args))
    print("first arguments:", args[0])
    print("Second arguments:", args[1])
    print("All arguments:", args)

my_function("Emil", "Tobias", "Linus")

# Using *args with Regular Arguments:
def my_function(greeting, *names):
    for name in names:
        print(greeting, name)

my_function("Hello", "Emil", "Tobias", "Linus")

# Practical Example with *args: 
def sum_all(*numbers):
 total = 0
 for num in numbers:
    total += num
 return total

print(sum_all(1, 2, 3))
print(sum_all(10, 20, 30, 40))
print(sum_all(5))

def find_max(*numbers):
    if len(numbers) == 0 :
        return None
    max_num = numbers[0]
    for num in numbers:
        if num  > max_num:
            max_num = num
    return max_num

print(find_max(3, 7, 2, 9, 1))


# Arbitrary Keyword Arguments - **kwargs:
def my_function(**kid):
    print("His last name is " + kid["lname"])

my_function(fname = "Tobias", lname = "Refsnes")
# What is **kwargs?

def show_info(**myvar):
    print("Type:",type(myvar))
    print("Name:", myvar["name"])
    print("Age:", myvar["age"])
    print("All data: ", myvar)

show_info(name= "Tobias", age = 30, city = "Bergen")

# Using **kwargs with Regular Arguments:
def show_user(username, **details):
    print("Username:", username)
    print("Additional details:")
    for key, value in details.items():
        print(" ", key + " : ", value)


show_user("emil123", age = 25, city = "Oslo", hobby ="coding")

# Combining *args and **kwargs:
def full_example(title, *args, **kwargs):
    print("Title:", title)
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

full_example("User Info", "Emil", "Tobias", age = 25, city = "Oslo")

# Unpacking Arguments:

# * to unpack them into individual arguments:
def add_three(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
result = add_three(*numbers)
print(result)

# Using ** to unpack a dictionary into keyword arguments:
def greet_person(fname, lname):
    print("Hello", fname, lname)

person = {"fname": "Emil", "lname": "Refsnes"}
greet_person(**person)
