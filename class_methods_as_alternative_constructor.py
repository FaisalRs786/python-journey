# there are times when you want to craete an object in different ways or with different initial values tehn what is provided by default constructor this is where class method is used as alternative constructor 

# for example we use simple constructor to initialize data
class employee:
    def __init__(self , name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def str_convert(cls, str):
        return cls(str.split("-")[0], str.split("-")[1]) #this classmethod will return instance of this class with these parameters 


obj = employee("harry" , 1200)
print(obj.name)
print(obj.salary)


# if user gives us data not in this format if gives data in string format as str = "harry-1200"
data = "harry-1200" # we pass data as we split the string as data.split("-") it will change the string in list as distribute from "-" it will changes str as ['harry' , '1200'] now pass data use indexes as in constructor 
obj1 = employee(data.split("-")[0],data.split("-")[1])
print(obj1.name)
print(obj1.salary)
# but this is not a good what if we have thousands of employee and create thousnads of objects and write this for each object 

#so we use classmethod as alternative constructor to handle this problem as 
# we craete class method in class with name str convert 
#now use class method as alternative constructor as 
str_data = 'faisal-2000000$'
obj2 = employee.str_convert(str_data)
print(obj2.name)
print(obj2.salary)



# an other example
class person:
    def __init__(self , name ,age):
        self.name = name 
        self.age = age 
    @classmethod
    def from_string(cls, string):
        name , age = string.split(",")
        return cls(name, age)

person1 = person.from_string("king,1233339")
print(person1.age)
print(person1.name)