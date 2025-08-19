# recursion is a process of defining something in terms of itself
# here is a example using recursion function to find factorial 
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)

# this recursion function works as when pass n = 5 
# n is not 0 and 1 so function goes to else statement 
# return 5 * factoril(5-1=4)
# 5 * factorial(4) then factorial(4) agian call  as 4 * factorial(4-1=3)
# 5 * 4 * factorial(3) then factorial(3) again call as 3 * factorial(3-1=2)
# 5 * 4 * 3 * factorial(2) then factorial(2) again call as 2 * factorial(2-1=1)
# 5 * 4 * 3 * 2 * factorial(1) then factorial(1) again call and it return 1
# now the final 
# 5 * 4 * 3 * 2 * 1 output is 120 

# now call function
print(factorial(5))
