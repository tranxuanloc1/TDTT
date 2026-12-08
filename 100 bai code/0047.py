n=int(input())
a=list(map(int,input().split()))
dem1=0
dem2=0
for i in a:
    if i>0:
        dem1+=1
for i in a:
    if i<0:
        dem2+=1
print(dem1,dem2)
for i in a:
    if i>0:
        print(i,end=" ")
print("")
for i in a:
    if i<0:
        print(i,end=" ")
