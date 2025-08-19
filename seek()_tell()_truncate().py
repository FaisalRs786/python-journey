# here we use seek() function to move the 10th by from file (f.txt) then print 5 characters after 10

# syantax of seek() function
with open('f.txt','r') as f:
    f.seek(10)
    data = f.read()
    print(data)


# here we use tell() function to check the current position of file
with open("f.txt","r") as f:
    f.seek(5)
    print(f.tell())

# here we use truncate() function and write data in file only 5 byte / letter
with open("f.txt",'w') as f:
    f.write('hello world')
    f.truncate(5)
    f.close()

