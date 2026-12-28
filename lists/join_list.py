list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
list3 = list1 + list2
print(list3)

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

for x in list2:
    list1.append(x)

print(list1)

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]


list1.extend(list2)
print(list1)

fruits = ["apple", "banana", "cherry", "apple"]
print(fruits.count("apple"))
print(fruits.index("banana"))