# python programming
# 1.procedural style code
# 2.object oriented style code
# 3.functional style code

L=[]
def f1(a):
    return a+100

for var in [10,20,30,20]:
    r=f1(var)
    L.append(r)
    print(r)
print("Final list:", L)
print(4500)
print('4500rs')
print("4500.32INR")


# variable-namespace/placeholder-holding a value
# variablename=value    is the intialization of a variable
# var name starts with alphabet or underscore and can contain alphabets, digits
#   var not allows space and specialchars
# var are case sensitive

productname="anu"
pid='s12'
pcost=4500
print(productname)
print(pid)
print(pcost)
# print('name is ',productname)  1st style
# print(f'name is {productname}')  2nd style
# print('name is %s' % productname)  3rd style
# print('name is {}'.format(productname))  4th style

# multiline string   
print('''data1 
data2
data3\n''')

print(f'''{productname} {pid} {pcost}''')

pname="webex"
pid="w12"
pcost=50000
pvendor="cisco"
psecret="Admin123"
print(f'''{pname} {pid} {pcost} {pvendor} {psecret}''')



# typecast:converting one type to another type
n=45
print(type(n))
# convert to float  ->float(n)
# convert to string  ->str(n)
print(float(n))
print(str(n))
print(n)
print(bool(n))




# keyboard(<STDIN>)  <---input()
# print-->Monitor(<STDOUT>)

n=input('Enter n value:')
print(n,float(n),str(n),type(n))

pname=input("enter product name:")
pid=input("enter product id:")
pcost=input("enter product cost:")
pvendor=input("enter product vendor:")
psecret=input("enter product secret:")
print(f'''{pname} {pid} {pcost} {pvendor} {psecret}''')



# operators
# arithmetic operators: +, -, *, /, %, **, //
# comparison operators: ==, !=, >, <, >=, <=
# logical operators: and, or, not
# assignment operators: =, +=, -=, *=, /=, %=, **=, //=
# bitwise operators: &, |, ^, ~, <<, >>


n=input("enter n value:")
print(n)

s1='40'
s2='60'
print(int(s1)+int(s2))  #100
print(s1+s2) #4060


# if(condition):
#  True block1
# elif(condition2):
#  True block2
# else:
#  False block
n=int(input("enter n value"))

if(n>0):
    print("n is positive")
elif(n<0):
    print("n is negative")
else:
    print("n is zero")



port=input("enter port number")
if int(port)>5001 and int(port)<6000:
    app="crm"
else:
    app="demo"
print(f'App selected: {app} running port {port}')



login_name=input("enter login name")
if str(login_name)=="root" or str(login_name)=="admin":
    print("true")
else:
    print("false")


shell=input("enter shell name:")
if str(shell)=="bash":
    profile="/etc/bashrc"
   
elif str(shell)=="ksh":
    profile="/etc/kshrc"
elif str(shell)=="csh":
    profile="/etc/cshrc"
else:
    profile=None
print(f'shell selected:{shell}  and profile:{profile}')
