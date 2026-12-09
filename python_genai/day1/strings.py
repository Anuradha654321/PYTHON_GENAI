# immutable, strings cannot be changed after creation,call by value
# list-mutable, lists can be changed after creation,call by reference

s='python'
print(s[1:4])
print(s[:1])  #oth index
print(s[1:])  #from index 1 to end
print(s[:])  #entire string
print(s[-1])  #last character
print(s[-3:-1])  #from third last to second last character
print(s[-3:])  #from third last to end
print(s[:-3])  #from start to third last character
print(s[-1:])  #from last character to end (same as s[-1])
print(s[-2:])  #from second last character to end   

# method- string methods in python
# these are built-in functions used to work with text strings
# help(str)
help(str.isdigit)

s = "  Hello Python  "

print(s.lower())                  # "  hello python  "
print(s.upper())                  # "  HELLO PYTHON  "
print(s.title())
print(s.strip())                  # "Hello Python"  #removes spaces,\n,
print(s.replace("Python", "AI"))  # "  Hello AI  "
print(s.split())                  # ['Hello', 'Python']
print(s.find("Python"))           # 8
print(s.count("o"))               # 2



n=input(str("enter a value"))

if n.isdigit():
    n=int(n)+100
   
    print(n)
else:
    print("Invalid input")


# print return type none  means false

if(print('hello')):
    print(True)
else:
    print(False)


# byte type data is used in data transmission
# encode and decode
b = s.encode()  # encode string to bytes
print(b)
print(b.decode())  # decode bytes back to string
