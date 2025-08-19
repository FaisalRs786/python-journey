# sytax of create dictionary 
dic1 = {
    1:"king", 2:"harry", 3:"python", 4:"c++", 5:"faisal" 
}

print(dic1[1]) # it prints value of key 1 which is king if  key 1 is not availabe it through error 
print(dic1.get(1)) # it prints value of key 1 which is king if key 1 is not availabe it return none 

# accessing multiple values 
print(dic1.keys()) # it prints all keys

for i in dic1.keys():
    print(dic1[i]) #key comes in i varibale and dic1[i] returns value 

# it prints all values 
print(dic1.values())

# it prints pair both key and values
print(dic1.items())

# example
for i ,j in dic1.items():
    print(f"the value corresponding to the {i} is {j}")
