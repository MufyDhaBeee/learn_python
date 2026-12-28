#=
x = 5
print(x)
# +=
x = 5
x += 3  #x= x + 3
print(x)
x = 5
x -= 3  #x = x - 3
print(x)
x = 5
x *= 3 #x = x * 3
print(x)
x = 5
x /= 3 #x = x / 3
print(x)
x = 5
x %= 3 #x = X % 3
print(x)
x = 5
x//=3   #x = x /3
print(x)

x = 5 
x **= 3  #x = x**3
print(x)

x=5
x &= 3   #x = x & 3
print(x)

x = 5
x |= 3
print(x)

x = 5
x ^= 3
print(x)

x = 5
x >>= 3
print(x)

x = 5
x <<= 3
print(x)

print(x := 3 )

numbers = [1, 2, 3, 4, 5]
if (count := len(numbers)) > 3:
    print(f"List has {count} elements")