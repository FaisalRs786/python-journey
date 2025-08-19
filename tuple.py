# create tuple
tup1 = (1, 2, 3, 4, True, "c++", "python")
print(tup1[0])
print(tup1[:])
print(tup1[3:6])
print(tup1[0:len(tup1):2])

# if condition in tuple
if "c++" in tup1:
    print("yes")
else:
    print("no")

# search in tuple

lst = [i for i in tup1 if i=="c++"]
print("tuple save as list",lst)

