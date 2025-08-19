# syntax of creationg class using class keyword 
# class classname:

# creating class person
class person:
    name = 'harry'
    occupation = "programmer"
    age = 40
    netwoorth = 10 
    def info(self):
        print(f"{self.name} is a {self.occupation} his/her age is {self.age} and it's net worth is {self.netwoorth}")

# create object of that class
obj1 = person()
obj1.info()

# here we use self keyword in info function as an argument if we call info function through object then data o that object is pass in to the function as 

obj2 = person()
obj2.name = 'faisal'
obj2.occupation = 'ai engineer'
obj2.age = 22
obj2.netwoorth = 900000000000000

obj2.info()