# example of using finally keyword with exception handling as
try:
    num = int(input("enter index to print value"))
    lst = [1,2,3]
    print(lst[num])
except IndexError:
    print("invalid index ")
finally:
    print("i am always run") 

# now use finally keyword with exception handling in function
def function():
    try:
        num = int(input("enter index to print value"))
        lst = [1,2,3]
        print(lst[num])
        return 1
    except IndexError:
        print("invalid index ")
        return 0
    finally:
        print("i am always run")

x = function()
print("x = ",x)

