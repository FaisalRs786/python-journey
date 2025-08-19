# docstrings write just after initilization of function, method, class or modules 
# here i create a docstring in  function as
def square(n):
    '''
    i am docstring of this function in this function take number n and return square of that n
    '''
    print(n**2)

# function call 
square(5)

# docstrings of function call
print(square.__doc__)
