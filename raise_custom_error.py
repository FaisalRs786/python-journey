# here in create a program that raise exception / error according to following condition\
num = int(input("enter number greater then 0"))
if int(num)<0:
    raise Exception("error: number is less then 0 ")
else:
    print("good")



# an other TypeError exception example
print("enter a number")
x = (input())
if not type(x) is int:
    print("runs")
    raise TypeError
else:
    print("good")


# an other valueError exception example
a = int(input("enter a number between 5 and 9"))
if a<5 or a>9:
    raise ValueError(" number should be between 5 and 9")
else:
    print("good")