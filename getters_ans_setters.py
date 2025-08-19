# getters in python are methods that are used to acces the values of an object's properties. they are used to return the value of specific property and are typically defined using the @property decorator
# example:

class myclass:
    def __init__(self , value):
        self.value = value
    

    # getter function
    @property     
    def value_getter(self):
        return 10*self.value  
    # this is a getter defined by @property decorator and return the value of specific property.



    # setter function 
    # getter function donot take any parameter and we canot set the value through setter method which can be added by decorating method by @property_name.setter
    @value_getter.setter # use property name that is getter function name is (value_getter)
    def value_setter_funct(self, value):
        self.value = value




obj1 = myclass(10) # object created and constructor get value 10 to assign value variable 

# setter that set value 10 by 11 

obj1.value_setter_funct = 11 # if we not use setter to make this function setter then it will not take value like this and through a error  

# getter function 
print(obj1.value_getter) # if we not use @property then it is not a getter function then it will not print like this and through error 