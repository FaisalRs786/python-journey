num = int(input("enter a number"))
match num:
    case _ if num<0:
        print("num is greater then 0")
    case 1:
        print("one")
    case 2:
        print("two")
    case 3:
        print("three")
    case _ :
        print("not valid number")