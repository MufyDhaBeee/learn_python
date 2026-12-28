x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))
#copy:
fs = frozenset({1, 2, 3})
cp = fs.copy()
print(fs)
print(cp)
#difference:
a = frozenset({1, 2, 3})
b = frozenset({3, 4, 5})
print(a.difference(b))
print(a - b)
#intersection:
a = frozenset({1, 2, 3, 4})
b = frozenset({3, 4, 5})
print(a.intersection(b))
print(a & b)
#isdisjoint:
a = frozenset({1, 2})
b = frozenset({3, 4})
c = frozenset({2, 3})
print(a.isdisjoint(b))
print(a.isdisjoint(c))
#issubset():
a = frozenset({1, 2})
b = frozenset({1, 2, 3})
print(a.issubset(b))
print(a <= b)
print(a < b)
#superset
a = frozenset({1, 2, 3})
b = frozenset({1, 2})
print(a.issuperset(b))
print(a >= b)
print(a > b)
#symmetric_difference:
a = frozenset({1, 2, 3})
b = frozenset({3, 4, 5})
print(a.symmetric_difference(b))
print(a ^ b)
#union:
a = frozenset({1 , 2, 3})
b = frozenset({3, 4, 5})
print(a.union(b))
print(a | b)

fs1 = frozenset({"apple", "banana","cherry"})
fs2 = frozenset({"banana","kiwi"})
fs3 = frozenset({"orange", "mango"})

print(fs1.union(fs2))
print(fs1.intersection(fs2))
print(fs1.difference(fs2))
print(fs1.symmetric_difference(fs2))

print(fs1.isdisjoint(fs3))
print(frozenset({"apple"}).issubset(fs1))
print(fs1.issuperset(frozenset({"apple"})))

a = {1, 2, 3}
b = {1, 2, 3, 4, 5}
c = {8, 9}

print(a.copy())        
print(a.issubset(b))     
print(b.issuperset(a))  
print(a.isdisjoint(c))   

a |= {4}
print(a)

