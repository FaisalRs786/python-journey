# create sets for opertaion
s1 = {1,2,3,4,5}
s2 = {6,7,8,9,10}

# runs methods one by one 

# union method
print(s1.union(s2))

#union update function
s1.update(s2)
print(s1)

# intersection function
print(s1.intersection(s2))

# intersection update
s1.intersection_update(s2)
print(s1)

# symmetric difference 
print(s1.symmetric_difference(s2))

#symmetric_difference_update
s1.symmetric_difference_update(s2)
print(s1)

# difference function 
print(s1.difference(s2))

# difference_update
s1.difference_update(s2)
print(s1)

# is disjoint 
print(s1.isdisjoint(s2))

# is superset
print(s1.issuperset(s2))

# is subset
print(s1.issubset(s2))

# Add function add value in set 
s1.add(11)
print(s1)

# remove() function remove the itme from set
s1.remove(11)
print(s1)

# pop() function it removes random elements from set 
item = s1.pop()
print(s1)
print(item)

# del delete set 
del s2

# clear() function erase all elements of set 
s1.clear()
print(s1)

