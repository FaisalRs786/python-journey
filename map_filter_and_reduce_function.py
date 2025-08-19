# these three function map , filter and reduce function are known as higher order functions in python
# these three function are used to apply function and its statement in each element of iterable object as list


# here we have list of numbers -> numbers =[1, 2, 3, 4, 5]
numbers = [1, 2, 3, 4, 5]


# MAP FUNCTION
# here first i apply map function on this iterable object
# synatax of map function 
# map(function , iterable) map function takes two arguments function and iterable an then apply function statements on each element of that iterable object
# as first i create a function that square the each argument 
square = lambda x : x*x  # here i create square lamda function
variable_for_save_as_list = list(map(square ,numbers)) # here i use map function which takes square function and numbers iterable obejct as arguments 
print(variable_for_save_as_list) 



# FILTER FUNCTION
# here now i apply reduce function on that iterable object numbers 
# syntax of reduce function 
# filter(predicate , iterable) it takes two arguments predicate(means a function that check the element meets requirement according to function statemnt return true or false if true then save it in other list  ) as we ahve function that check value is greater then 3 if > three then return true other wise false 
def check(num):
    return num>3
# now we pass this function and iterable object as argument in filter function
new_numbers_after_filters = list(filter(check,numbers)) 
print("new list after apply filter function ",new_numbers_after_filters)



# REDUCE FUNCTION
# here we use reduce function to iterable object this reduce function also takes function and iterable object as an arguments 
# synatx of reduce function 
# reduce(function , iterable)  reduce function also apply function statement on each element of iterable object but it takes pair of elements then apply statemnt then again take pair until it reduce the list as
# we have function that sum two numbers
def sum(num1, num2):
    return num1+num2
# and now we pass this function as argument in  reduce function

# first we have to import reduce function  as 
from functools import reduce
sum_variable = reduce(sum , numbers) # it takes first two num then take sum of both and again take an other pair and reapets until reduce as we have list [1,2,3,4,5] firts [1+2,3,4,5] =[3,3,4,5] ->[3+3 ,4,5]=[6,4,5]->[6+4, 5]=[10,5]->[10+5] = [15]
print("sum of list if numbers ", sum_variable) 