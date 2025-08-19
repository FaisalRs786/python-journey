# create a set syntax of set
fruits = {"apple" , "mango", "banana", "apple", "banana"}
# set does not print duplicates value 
print(fruits)

# empty set 
s1 = {}
print(type(s1))
# python thinks it is a dictionary type data type

# so empty set can be written as using set() keyword / constructor
s2 = set()
print(type(s2))

# other method to define set

s3 = set(("apple", "mango", "banana", "apple", "mango"))
print(s3)
