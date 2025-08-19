# first i create a simple program that take intiger type input from user
a = int(input("enter a intiger number to generate a table"))
print(f"the table of {a} is:")

for i in range(1,11):
    print(f"{a} X {i} = {int(a)*i}")
# this is simple program that does not handle error if user input intiger then runs and if input an other type value then error accured


# NOW I HANDLE ERROR IN THIS CODE USING EXCEPTION HANDLING TECHNIQUE AS 
a = input("enter a intiger number to generate a table")
print(f"the table of {a} is:")

try:
    for i in range(1,11):
        print(f"{a} X {i} = {int(a)*i}")
except:
    print("your input is not a intiger")
# now if user input wrong input progrm runs and go to the expext code



# in some lines of codes multiple types of exception are coming so we use multiple types of except
try:
    a = int(input("enter a intiger number"))
    lst1 =[10,20]
    print(lst1[a])
except IndexError:
    print("your input is does not match with index")
except ValueError:
    print("input value is not a intiger")