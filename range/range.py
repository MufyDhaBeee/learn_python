# python range:
x = range(10)
print(list(x))

y = range(3, 10)
print(list(y))

z = range(3, 10, 2)
print(list(z))

# 1. for Loops & Displaying Ranges:
for i in range(10):
    print(i)

print(list(range(5)))
print(list(range(1, 6, )))
print(list(range(5, 20, 3)))

# 2. Indexing & Slicing Ranges:
r = range(10)
print(r[2])
print(r[:3])
print(list(r[:3]))

# 3. Membership Testing (in) & Length (len()):
r = range(0, 10, 2)

print(6 in r)
print(7 in r)
print(len(r))

r = range(0, 10, 2)
print(len(r))