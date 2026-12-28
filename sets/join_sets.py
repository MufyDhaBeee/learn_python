#union:
set1 = {"a", "b","c"}
set2 = {1, 2 , 3}
set3 = set1.union(set2)
print(set3)

#pipe operator:
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = set1 | set2
print(set3)

#join multiple sets:
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}
myset = set1.union(set2, set3, set4)
print(myset)
#pipe operator:
set1 = {"a", "b","c","d"}
set2 = {1, 2, 3}
set3 = {"John","Elena"}
set4 = {"apple", "bananas","cherry"}
myset = set1 | set2 | set3 | set4 
print(myset)
#Join a Set and a Tuple:
x = {"a", "b", "c"}
y = (1, 2, 3)
z = x.union(y)
print(z)
#update:
set1 = {"a","b","c"}
set2 = {1,2,3}
set1.update(set2)
print(set1)
#intersection:
set1 = {"apple","banana","cherry"}
set2 = {"google","microsoft", "apple"}
set3 = set1.intersection(set2)
print(set3)
# & operator:
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 & set2
print(set3)

#intersection_update:]
set1 = {"apple","banana","cherry"}
set2 = {"google","microsoft","apple"}
set1.intersection_update(set2)
print(set1)

set1 = {"apple", 1, "banana", 0, "cherry"}
set2 = {False, "google", 1,"apple", 2,True}
set3 = set1.intersection(set2)
print(set3)

#Difference:
set1 = {"apple", "banana","cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.difference(set2)
print(set3)

#using - operaator:
set1 = {"apple", "banana","cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1 - set2
print(set3)

#difference_update:
set1 = {"apple", "banana","cherry"}
set2 = {"google","microsoft","apple"}
set1.difference_update(set2)
print(set3)

#symmetric_difference:
set1 = {"apple", "banana","cherry"}
set2 = {"google","microsoft","apple"}
set3 = set1.symmetric_difference(set2)
print(set3)
# ^ (caret) operator:
set1 = {"apple","banana","cherry"}
set2 ={"google","microsoft","apple"}
set3 = set1 ^ set2
print(set3)

#symmetric_difference_update:
set1 = {"apple", "banana","cherry"}
set2 = {"google", "microsoft", "apple"}
set1.symmetric_difference_update(set2)
print(set1)

