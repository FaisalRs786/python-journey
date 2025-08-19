#python provides several ways to manipulate files today we discuss how to handle files in python
# first we have to open a file to perform operation on that file

# reading a data from file 
f_for_read = open("f.txt","r") # here we open file for r means reading
# and now data of file comes in f_for_read variable and when we print(f) it print whole data of "file_handling_example.txt" file but it does not print in readable manner 
print(f_for_read)
# read data from that file as
read_data = f_for_read.read()
print(read_data)

# writing data in file open file for writing 
f_for_write = open("f.txt","w")
f_for_write.write("this is new data that \n in this file because i \n perform write operation on file ")



