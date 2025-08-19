# we have tuple
countries = ("russia", "pakistan", "india", "spain" , "france", "japan")
print("tuple before apply changes",countries)
# we cannot make changes to this tuple so convert first it into list
temp_list = list(countries)
temp_list.append("itly")
temp_list.pop(0) # remove item form list at index 0
temp_list[1] = "finland"
# now convert that changes list into tuple again
countries = tuple(temp_list)
print("tuple after apply changes",countries)

# TUPLE METHODS
# count method
print(countries.count("pakistan")) # that count how many times pakistan comes into tuple

# index method
print(countries.index("pakistan")) # that print index of tuple at which pakistan present
print(countries.index("spain" , 2 , 5)) # that search from 2 to 5-1 indexes and print index at which spain present
