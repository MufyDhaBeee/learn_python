# simple generator (yield):

def my_generator():
    yield 1
    yield 2
    yield 3

for value in my_generator():
    print(value)

# stateful loop generator(count_up_to):
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1

for num in count_up_to(5):
    print(num)
#  Generators Saves Memory:
# 1. Generators Saves Memory:
def large_sequence(n):
    for i in range(n):
        yield i

gen = large_sequence(1000000)
print(next(gen))
print(next(gen))
print(next(gen))

# Using next() with Generators:

def simple_gen():
    yield "Emil"
    yield "Tobias"
    yield "Linus"

gen = simple_gen()
print(next(gen))
print(next(gen))
print(next(gen))

# StopIteration Exception:
#def simple_gen():
  #yield 1
  #yield 2


#gen = simple_gen()
#print(next(gen))  
#print(next(gen)) 
#print(next(gen))  

# genarator expression:
list_comp = [x * x for x in range(5)]
print(list_comp)

gen_exp = (x * x for x in range(5))
print(gen_exp)
print(list(gen_exp))

total = sum(x * x for x in range(10))
print(total)


# 2. Infinite Fibonacci Sequence Generator:
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


gen = fibonacci()
for _ in range(100):
  print(next(gen))

  # . Generator Methods: send() & close():
def echo_generator():
 while True:
    received = yield
    print("Received: ", received)
      
gen = echo_generator()
next(gen)
gen.send("Hello")
gen.send("World")

# The close() method stops the generator:
def my_gen():
    try:
        yield 1
        yield 2
        yield 3
    finally:
        print("Generator closed")

gen = my_gen()
print(next(gen))
gen.close()



def count_up_to(n):
  count = 1
  while count <= n:
    yield count
    count += 1


def count_up_to_list(n):
  result = []
  count = 1
  while count <= n:
    result.append(count)
    count += 1
  return result