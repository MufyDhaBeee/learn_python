thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)

thislist = [700, 2, 40, 400, 80]
thislist.sort()
print(thislist)

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)

thislist= [100,50,65,82,23]
thislist.sort(reverse = True)
print(thislist)

def myfunc(n):
 return abs(n - 50)

 thislist = [100, 50, 65, 82, 23]
 thislist.sort(key = myfunc)
 print(thislist)

 thislist = ["banana", "Orange", "kiwi", "cherry"]
 thislist.sort()
 print(thislist)

thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)

thislist = ["banana", "Orange","Kiwi", "cherry"]
thislist.reverse()
print(thislist)


