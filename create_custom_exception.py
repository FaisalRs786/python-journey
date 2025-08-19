class invalidageexception(Exception):
    "good"
    pass
try:
    age = int(input("enter your age"))
    if age<18:
        raise invalidageexception
except:
    print("invalid age")