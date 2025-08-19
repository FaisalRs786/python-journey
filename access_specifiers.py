# access specifers / modifiers in python programming are used to limit the access of class variable and class methods outside of class while implementing the concept of inheritence
# public access specifiers all the varible and methods in python are by default public
 
# private access specifiers variable or methods of class only accessable inside the class we can not use private members inside of class
# syntax of make private access as use double underscode __ as make name private __name
# we can not access private variable / methods directly ass obj.__name it gives error 
# but we can access it indirectly as use name mangeling as obj._classname__name 

# protected specifiers use as single underscore _name it can access diredctly

class employee:
    def __init__(self , name , id):
        self.__name  = name # private use double underscore __
        self._id = id # protected use single underscore _
    

obj = employee("faisal", 12)
print(obj._employee__name) # name mangeling access indirectly private member of class 
print(obj._id)

