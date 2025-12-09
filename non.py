#to print nonrepeataive element of a list
l=[1,2,3,4,1,2,3]
o/p: 4
l=[1,2,3,4,4,123,1,2,3]

for i in range(len(l)):
    if l.count(l[i])==1:
        print(l[i])
        break 
l=[1,2,3,4,4,8,1,2,3]

d=fromkeys(l,0)
for i in l:
    d[i]+=1 

for i in d:
    if d[i]==1:
        print(i)
        break
    


l=[1,2,3,4,4,8,1,2,3,8,123456]
res=0
for i in range(len(l)):
    res^=l[i]
print(res)
