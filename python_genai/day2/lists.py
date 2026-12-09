# list-collection of different types of elements/values
#list is mutable

p=[1,'laptop',5999]
print(type(p))

# listName.pop(index) removes and returns the element at the specified index
# if index is not provided, it removes and returns the last element
p.append('hello')
print(p)
p.insert(1,'lapi')
print(p)

n=input("enter no. of devices")
n=int(n)
for i in range(n):
    dev=input("enter device name")
    if dev in p:
        print("Device already exists")
        continue
    else:
        devices.append(dev)

    p.append(dev)
print(p)


