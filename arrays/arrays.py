cars = ["Ford", "Volvo", "BMW"]

x = cars[0]
print(x)

cars[0] = "Toyato"
print(cars)

print(len(cars))

# looping array elements:
#1. Looping, Adding & Removing:

cars = ["Ford", "Volvo", "BMW"]

# Loop through elements
for x in cars:
  print(x)

cars.append("Honda") 
print(cars)
cars.pop(1) 
print(cars) 
cars.remove("BMW")
print(cars)




