# in this we are going to pratice how to import modules and how we access functions of that moduls
# here we import module and work with function of math module 
num = input("enter a number ")



import math # here we imports all mmaths module function 
print(math.sqrt(int(num)))



from math import sqrt , pi  # here in this way we can import only sqrt and pi function of math 
print(sqrt(int(num)))  # here we import sqrt function we can use direct without using of math.



from math import pi as payee  # here we use as key word to chnage accessable name of any function and we can access it with that key word as we acces pi abs payee 
print(int(num)*payee)



# dir keyword used to see all function andd variable that come through module 
# as here we import math module and use dir to see all functions of math module 
import math as m # here we use as keyword 
print(dir(m))



# we can import our created file and all function and variable of file in our other file as i crate a  file name importing_example_file.py import function of that file into this file and acces and runs
import importing_example_file 
importing_example_file.well()
print(importing_example_file.name)
print(importing_example_file.king)

 