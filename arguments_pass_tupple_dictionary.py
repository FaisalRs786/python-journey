# average function
def average(a=3 , b=5):
    print("average of two numbers =",(a+b)/2)

average(1,2)
average(1)
average(b=3)
average(a=5)
average(b=10 , a =20)

# arguments pass as tupple as create function 

def average2(*numbers):
    sum = 0
    for i in numbers:
        sum = sum + i
    print("average of all numbers =", sum/len(numbers))

# function call
average2(1,2,3,4,5,6,7,8,9)


# arguments pass as distionary as create function

def name(**names):
    print("hello", names["fname"], names["mname"], names["lname"])

#function call 
name(mname = "rehman", fname = "faisal", lname = "soomro")


