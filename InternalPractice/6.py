list1=[1,2,3,4,5]
list2=[4,5,6,7]
com = []
for i in range(len(list1)):
    if list1[i] in list2:
        com.append(list1[i])
print(com)
newl1 = list(set(list1) - (set(list2)))
newl2 = list(set(list2) - (set(list1)))
comm = list(set(list1) & set(list2))
print(newl1)
print(newl2)
'''
newl1 = list(set(list1) - list(set(list2)))
newl2 = list(set(list2) - list(set(list1)))
comm = list(set(list1) & set(list2))
'''