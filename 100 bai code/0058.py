n=int(input())
a=[]
while True:
    i=input()
    if i=="":
        break
    a.append(int(i))
b=[0]*(max(a)+1)
c=set()
for i in range(0,len(a)):
    b[a[i]]+=1
for i in range(0,len(a)):
    if a[i]not in c:
        print(a[i],b[a[i]])
        c.add(a[i])
