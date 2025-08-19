# when a class is derived form another class the child class will inherit all the public and protected propertied and methods from parent class 
# syntax of inherritence 
# class parentclass(child_class):
# example of inheritence 
class employee :
    def __init__(self, name, id):
        self.name = name
        self.id = id
    
    def showdetail(self):
        print(f"the name of employee {self.id} is {self.name}")

class programmer(employee):
    def show_language(self):
        print(" the default language is python ")

obj = programmer("faisal", "123")
obj.show_language()
obj.showdetail()