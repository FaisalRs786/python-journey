# list methods

lst = [1, 2, 3, 4, 5, 6, 7]
lst.append(8) # insert 8 at last of list
lst.sort() # sort list in assending order
lst.sort(reverse=True) # sort list in dessending order
lst.reverse() # reverse the list
print("the element availabe at index 5-1 is",lst.index(5)) # print value of list at index 1
print("5 available",lst.count(5),"times in list") # count how many times 5 is availalbe

# change not makes in orignal list using copy method
m = lst.copy()
m[1] = 0
print("after change accur in list m the list m  is",m)

# chnage makes in orignal list when not use copy method
n = lst
n[1] = 0
print("change accur in orignal list ",lst)

#insert method
lst.insert(1,100) # insert 100 at index 1

# extend function 
lst.extend(m) # extend list lst with list m at the last of lst

# concatinate list 
k = lst+n+m
print("list k which is concatinate of list lst+m+n",k)
print(lst)
