# in python 'is' and '==' both are comparision operators that can be used to check if two values are equal , how ever 
# there are some important differnece between the two that that you should be aware of 
# 1: is operator compares the identity of two objects , check exact location of object in memory
# == operators compares the value of object 

# example
a = 4 
b = 4
print(a is b)
print(a == b)



a = [1,2,3]
b = [1,2,3]
print(a is b)
print(a == b)
# string are immutable 



a = "king"
b = "king"
print(a is b)
print(a == b)

