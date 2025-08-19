# fibinacci sequence using recursion technique
num1 = 0
num2 = 1
def fibonacci(n):
    global num1 , num2
    if n==0:
        return
    else:
        print(num1,end=",")
        temp = num1
        num1 = num2
        num2 = temp+num2
        fibonacci(n-1)

# function call
fibonacci(20)
