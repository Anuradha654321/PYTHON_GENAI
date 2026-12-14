# class-type - a blueprint for creating objects
# attribute - a variable that belongs to an object of a class
# example
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

p1=Person("Alice",25)
print(p1.name)
print(p1.age)
# overwrite
p1.name="Bob"
p1.age=30
print(p1.name)
print(p1.age)


# object based initialisation
p2=Person("Charlie",35)
print(p2.name)
print(p2.age)
# overwrite object based initialisation
p2.name="David"
p2.age=40
print(p2.name)
print(p2.age)

class enrollment:
    obj=enroll()
    obj.name='leo'
    obj.age=22



