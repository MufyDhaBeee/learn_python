# 1. Tuple & String — iter() + next():
mytuple = ("apple", "banana","cherry")
myit = iter(mytuple)

print(next(myit))
print(next(myit))
print(next(myit))

mystr = "banana"
str_it = iter(mystr)

print(next(str_it))
print(next(str_it))
print(next(str_it))



# Create an Iterator:
class MyNumbers:

  def __iter__(self):
    self.a = 1
    return self

  def __next__(self):
    x = self.a
    self.a += 1
    return x


myclass = MyNumbers()
myiter = iter(myclass)

print(next(myiter))  
print(next(myiter))  
print(next(myiter))  
print(next(myiter))  
print(next(myiter))  

