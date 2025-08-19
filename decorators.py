# decorators are powerfull tool and versatile tool that allow you to modify the behaviour of function and methods they are a way to extend the functionalty of a function or method without modifying its souce code 


# now we create a decor fucntion that decor function hello()

# decorator function takes function as an argument and return function as
def decor_function(fx):
    def decor_func_return():
        print("hello and wellcome to decorator function ")
        fx()
        print("thanks for using decorator function")
    
    return decor_func_return()

# now use this decor function to decor any function as write @decor_function_name before its def as with hello function 

# first we have a function hello that only print hello world
@decor_function
def hello():
    print("hello world")

    
# another example for decor function that pass and take argument
# decor function
def add_decor_function(fx):
    def add_decor_return_funct(*args , **kwargs):
        print("hello nad wellcome add decor function")
        fx(*args , **kwargs)
        print("thanks for using decor function")
    return add_decor_return_funct


@add_decor_function
def add(a,b):
    print("sum of two numbers is ",a+b)

add(1,2)
# or 

# add_decor_function(add)(1,2)
