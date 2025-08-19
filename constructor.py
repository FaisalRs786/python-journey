# a constructor is a special method in a class used to create and initialize an object of class constructor is invoked automatically when an   object of a class is created 
# syntax of constructor 
# def __init__(self)

class abc:
    def __init__(self):
        print(" i am constructor and telling you that object is created ")

# create object 

obj = abc()

# constructor as argument pass

class student:
    def __init__(self, name, age, roll_no ):
        self.name = name
        self.age = age 
        self.roll_no = roll_no
    def info(self):
        print(f"{self.name} is a student and age is {self.age} and roll no: is {self.roll_no}" )

# create object
# and pass argument because we create constructoor as pass argument 
 
obj1 = student("afzal" , 10 , 110)
obj1.info()