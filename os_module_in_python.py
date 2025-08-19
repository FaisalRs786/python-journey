# os module is used for interactiong for with the operationg system it allows you to perform a wide varietyof tasks such as reading and writing files interacting with the filesystem, and running system commands
# here we import os module and work with files 


import os
# create file 
os.mkdir("file_name") # use mkdir to crate file 


# use loop to create multiple files in file_name directory or folder
for folder in range(0,20):
    os.mkdir(f"file_name/folder{folder+1}") # here first file_name folder creater in upper statement and in file_name folder 0 t0 20 folder creatad with name (folder folder+1) = folder 1


# rename folder
os.rename("file_name","folder_lists")



# list all folders that are in folders 
f_list = os.listdir("folder_lists") # list all folders that are  in folder_lists
print(f_list)


# print location of your current directory
print("we are in folder ",os.getcwd())


# change folder / directory 
os.chdir("user")
print("now we are in folder ",os.getcwd())
