list1=[12,45,30,8]
list1=list(set(list1))
sec=0
high=0
for i in range(len(list1)):
    if (list1[i] > list1[sec]):
        if(list1[i] > list1[high]):
            sec=high
            high=i
        
print(f'{list1[sec]}')