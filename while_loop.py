i = 0
while(i<=3):
    print("here value of i =",i,end=",\n")
    i = i+1

count = 0
while(count<100):
    print("value of count less then 100")
    count = int(input("enter value again"))
else:
    print("value of count is greater then 100")

# do while loop 

num = 0
list1 = ["c","c++","python","c#","java"]
size = len(list1)
while 'true':
    print(list1[num])
    num = num+1
    if(num<size):
        continue
    else:
        break
