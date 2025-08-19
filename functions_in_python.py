# define or create a function 
def calculateGmean(a,b):
    mean = float((a*b)/(a+b))
    print("geometric mean of these two num is =",mean)

num1 = float(input("enter number 1 "))
num2 = float(input("enter number 2 "))

# call function
calculateGmean(num1,num2)