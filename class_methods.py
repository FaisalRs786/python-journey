# class variable are used to chnage the data of class variable as 
class employee:
    company = "tesla" #class varibale 

    def show(self):
        print(f"the name of company is {self.company} and employee is {self.name} ")
    
# class methods to change data of class variable 
    @classmethod
    def change_class_variable(cls , newcompany):
        cls.company = newcompany

obj = employee()
obj.name = "harry"
obj.show()
obj.change_class_variable("apple")
obj.show()
print(employee.company)