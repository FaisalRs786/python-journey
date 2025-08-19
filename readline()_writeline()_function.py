# readline() and writelione() are made for read and write line by line  data from file
# first we open file operation here we open file f.txt file to perfom readline and writeline operation
'''f_for_read = open("f.txt","r")
read_data = f_for_read.readline()
print(read_data)


# this only read single line from file we use loop to read whole file line by line untill file end
# we already open file for readading now apply readline function
while True:
    read_data = f_for_read.readline()
    if not read_data:
        break
    print(read_data)
'''
# here we write file using writeline()
f_for_write = open("f.txt","w")
data = "line1 jshjdsd\nline2 mjdkskd\nline3 jdjshdjs\n"
f_for_write.writelines(data)
print(f_for_write)
f_for_write.close()
