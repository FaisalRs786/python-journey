# here is a exapmle of create program without use of enumerate function in this we create a temperory variable to control index as
marks = [1,2,3,80,5,8]
index = 0
for mark in marks:
    print(mark)
    if(index == 3):
        print("good")
    index = index +1

# here is example of use enumerate function no need of to create a temperory variable to control index as

for index_varible , marks_variable in enumerate(marks):
    print(marks_variable)
    if index_varible == 3:
        print("good")