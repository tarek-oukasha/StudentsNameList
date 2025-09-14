var_list=["bright","champs",1,2,3,20.1,5]
print(var_list[0])
#find how many items there are in the list
print(len(var_list))

#print every item in the list one by one

#print(var_list[0])
#print(var_list[1])
#print(var_list[2])
#print(var_list[3])
#print(var_list[4])
#print(var_list[5])

count=len(var_list)

for i in range (len(var_list)):
    print(var_list[i])

#print first four elements from the list

for i in range (4):
    print(var_list[i])

print(var_list[0:4])

#print the items from inex 4 to the last element

print(var_list[4:7])

print(var_list[4:len(var_list)])