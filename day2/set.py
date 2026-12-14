# set-collection of unordered items
# it is not index based
# it is not key:value pair
# it doesnt allow duplicate items


s={'d1',10,'d2','d3'}
print(s)
s.add('d4')
print(s)
s.update(['d5','d6'])
print(s)
s.remove(10)
print(s)
s.discard('d1')
print(s)
s.pop()
print(s)


# union |,intersection &,difference -,
a={1,2,3}
b={3,4,5}
print(a|b) # union
print(a&b) # intersection
print(a-b) # difference   -unique item in a compared to b
print(a.symmetric_difference(b)) # symmetric difference
print(b-a) # difference   -unique item in b compared to a
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))


