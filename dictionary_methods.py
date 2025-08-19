# first create a new dictionaries 
dic1 = {
    1:122, 2:222, 3:322, 4:422
}
dic2 ={
    5:522, 6:622, 7:722
}

# update function
dic1.update(dic2) # it updates all key and values of dic2 in dic1
print(dic1)

# clear method 
dic2.clear() # it clear whole dic2
print(dic2)

# pop method 
dic1.pop(1) # it removes key 1 and its value
print(dic1)

# pop item method 
dic1.popitem() # it remove last key and its value in dic1
print(dic1)

# del keyword
del dic1[2] # it delete only key 2 and its value 
print(dic1)
del dic1 # it delete whole dictionary dic 1
# print(dic1)