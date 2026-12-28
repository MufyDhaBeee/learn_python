#and operator:
a = 200
b = 33
c = 500
if a > b and c > a:
    print("Both condition are true")

#or operator:
a = 200
b = 33
c = 500
if a > b or a > c:
    print("At least one of condition is true ")
#not operator:
a = 33
b = 200
if not a > b:
    print("a is NOT greater than b")

#combining multiple operators:
age = 25
is_student = False
has_discount_code = True
if(age < 18 or age > 65) and not is_student or has_discount_code:
    print("Discount applies!")

#Using Parentheses for Clarity:
temperature = 25
is_raining = False
is_weekend = True
if (temperature > 20 and not is_raining) or is_weekend:
    print("Great day for outdoor activities!")

    #more examples:
#user authentication:
username = "Tobias"
password = "secret123"
is_verfied = True

if username and password and is_verfied:
    print("Login Successful")
else:
    print("Login failed")

username = "Rocky"
password = "RockStar123"
is_verfied = False

if username and password and is_verfied:
    print('Login Successful')
else:
    print("login Failed")

#range checking:
score = 85

if score >= 0 and score <= 100:
    print("Valid Score")
else:
    print("Invalid Score")

if score >= 0 and score <= 100:
    print("Valid Score")
else:
    print("Invalid Score")