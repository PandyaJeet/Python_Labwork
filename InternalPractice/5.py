l = []
avg=0
print("Enter marks : " , end="")
for i in range (5):
    j = int(input())
    l.append(j)
    avg+=l[i]
avg=avg/5
occ=0
high=0
lower = 0
for i in range(5):
    if(l[i]>l[high]):
        high=i
    elif(l[i]<l[lower]):
        lower=i
    if (l[i]>avg):
        occ+=1
print("Highest : "+f'{l[high]}')
print("Lowest : "+f'{l[lower]}')
print("Average : "+f'{avg}')
print("Marks above avg : "+f'{occ}')
