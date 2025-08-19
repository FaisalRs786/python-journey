# create a list of numbers

lst1 = [i for i in range(10)]
print(lst1)

lst2 = [i*i for i in range(10)]
print(lst2)

# list with condition 
lst3 = [i for i in range(10) if i%2==0]
print(lst3)

lst4 = [i*3 for i in range(10) if i%2==0]
print(lst4)


# search from list
list1 = ["faisal", "afzal", "asad", "fahad" , "mubeen"]
for i in list1:
     if "al" in i:
          print(i)

# search from previous list and save in new list to craete new list as
list2_names = [names for names in list1 if "ad" in names]
print(list2_names)

