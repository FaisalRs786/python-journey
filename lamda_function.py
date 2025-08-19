# lamda function is used when we create small function we used lamda to create function in a single line without function name 

# as here we create function with out uding lambda
def double(num):
    return num*2
print(double(10))
# here we can see we create small function that double value but same thing we can do with lamda



# here we use lamda
# lambda arguments : expression (syntax)
result = (lambda num : num*2)
print(result(5))



# we use lambda funtion to pass multiple arguments 
average_var = lambda a, b, c : (a+b+c)/3
print(average_var(1,2,3))



# we can pass function as an argument
def test( fx , value1, value2, value3 ): #in this test function we can pass 4 arguments 
     return (fx(value1, value2, value3))*10
print(test(lambda a, b, c : (a+b+c)/3 , 1,2,3)) #here we call function and pass lamda function as argument and other 3 values


