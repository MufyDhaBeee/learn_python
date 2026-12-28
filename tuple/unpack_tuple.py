# Packing:
fruits = ("apple", "banana", "cherry")

# Unpacking:
(green, yellow, red) = fruits

print(green)
print(yellow)
print(red)

# * astrisk:
fruits = ("apple","banana","cherry","strawberry","raspberry")
(green, yellow, *red) = fruits
print(green)
print(yellow)
print(red)

fruits = ("apple", "mango","pappaya", "pineapple","cherry")
(green , *tropic, red) = fruits
print(green)
print(tropic)
print(red)