# functional programming

# 1.lambda       -python key,act as unnamed function,function callwith argument and return value,anonymous function
    # lambda <list of args> : basic operation


# named function call with args
def f1(a1,a2):
    return a1 + a2
f1(10,20)

# unnamed function call witha args
f2=lambda a1,a2 :a1+a2
print(f2(10,20))


# list comprehension
l=[]
for var in [10,20,30,40,50]:
    r=var+100
    l.append(r)
print(l)


print(list(map(lambda a:a+100,[10,20,30,40,50])))

# iterators

s='hello'
it=iter(s)
print(it)

# 1.manual-->next obj-->value-->stop iteration
s=iter('hello')
print(next(s))
print(next(s))
print(next(s))
print(next(s))
print(next(s))
# print(next(s))  # This will raise StopIteration


# 2.automatic--->for loop
s=iter('hello')
for char in s:
    print(char)

# typecast to list
s=iter('hello')
l=list(s)
print(l)


# generator
# function--returns an object/address is called generator
# yield keyword

def f():
    return 10

def g():
    yield 10
print(type(f),type(g))
print(type(f()))
print(type(g()))


# map(function,collection)----->generator,used in calculations
# example
def square(x):
    return x*x
nums=[1,2,3,4,5]
result=map(square,nums)
print(result)
print(list(result))


print(list(map(lambda a:a+100,[10,20,30,40,50])))


# filter(function,collection)----->generator,it returns true value only
# example
def is_even(x):
    return x % 2 == 0
nums=[1,2,3,4,5]
result=filter(is_even,nums)
print(result)
print(list(result))

