# iterate stirng using for loop 
name = "faisal"
for i in name:
    print(i,end=", ")
print("")

# iterate list using for loop
list_of_colors = ["red","green","yellow","brown","black"]
for color in list_of_colors:
    print(color,end=" ")
    for chr in color:
      print(chr,end=", ")
    print("")

# print from range function  

for num in range(5):
   print(num)

for num in range(1,5):
   print(num)

for num in range(1,12,2):
   print(num)
