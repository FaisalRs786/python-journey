# CLASS VARIABLE 
# class variable are defined at the class level and are shared among all instance of class and are defined outside of any method 
# EXMAPLE OF CLASS VARIABLE 
class employee:
    no_of_employee = 0 #class variable 
    def __init__(self , name ):
        self.name = name
        employee.no_of_employee +=1

obj = employee("faisal")
print(employee.no_of_employee)


# INSTANCE VARIABLE 
# instance variable are defined at the instance level and are unique to each instance of class.
#EXAMPLE OF INSTANCE VARIABLE 
class myclass:
    def __init__(self, name):
        self.name = name # instance variable 
    def print_name(self):
        print(self.name)

obj1 = myclass("harry")
obj1.print_name()