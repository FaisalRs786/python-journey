# here i craete a program of encoding and and decoding of some message lecture 40
message = input("write your messsage here \n")
if int(len(message)<3):
    message_encode = list(message)
    message_encode.reverse()
    for i in range(len(message_encode)):
        print(message_encode[i],end="")
else:
    #first convert string in to list
    message_encode = list(message)
    # this take first letter of string and append at last
    message_encode.append(message_encode.pop(0))
    # random characters that i add at starting and last of arry
    random_start = ["f","a","i"]
    random_last = ["s","a","l"]
    # adding random at the starting
    for insert_strt in range(0,3):
        message_encode.insert(insert_strt,random_start[insert_strt])
    #adding random at the end
    for insert_last in range(0,3):
        message_encode.append(random_last[insert_last])
    # print string after encoding
    for i in range(len(message_encode)):
        print(message_encode[i],end="")

# decoding 
length = int(len(message_encode))
choice = input(" \ndo you want to decode your message if yes then press Y")
if choice == "y" or choice =="Y":
    if len(message_encode)<3:
        print(type(message_encode))
        print(message_encode[1],end="")
        print(message_encode[0])
    else:
        for pop_first_three in range(0,3):
            message_encode.pop(0)
        for pop_last_three in range(0,3):
            message_encode.pop(-1)
        message_encode.insert(0,message_encode.pop(-1))
            # print string after encoding
        for i in range(len(message_encode)):
            print(message_encode[i],end="")
else:
    print("thanks for encode your message")