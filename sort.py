#sort

List = [5,4,2,3,1]

List.sort(reverse=False)

#Bubble sort

List = [5,4,2,3,1]

for i in range(0,len(List)):
    for j in range(i,len(List)):
        if List[i] < List[j] :
            List[i],List[j] = List[j], List[i]

print(List)



List = [5,4,2,3,1]

for i in range(0,len(List)):
    minElement = 10000000
    minLocation = -1
    for j in range(i,len(List)):
        if minElement > List[j]:
            minElement = List[j]
            minLocation = j
            List[i],List[j] = List[j],List[i]

print(List)
